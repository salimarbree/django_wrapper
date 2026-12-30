"""Global filter backend with dynamic search and ordering fields.

Every ModelViewSet gets this backend from settings.DEFAULT_FILTER_BACKENDS.
Views need no configuration. Search fields are detected from the model
text fields, or can be set on the view with `search_fields`.
"""

from dataclasses import dataclass, field

from django.core.exceptions import FieldDoesNotExist, ValidationError as DjangoValidationError
from django.db import models
from rest_framework import exceptions as drf_exceptions
from rest_framework.filters import BaseFilterBackend

RESERVED_PARAMS = {"page", "page_size", "search", "q", "ordering", "format"}

TEXT_FIELD_TYPES = (
    models.CharField,
    models.TextField,
    models.EmailField,
    models.SlugField,
    models.URLField,
)


@dataclass
class _Spec:
    model: type
    search_fields: list[str] | None = None
    filter_fields: list[str] | None = None
    ordering_fields: list[str] | None = None
    default_ordering: list[str] = field(default_factory=list)


def _concrete_fields(model):
    return [f for f in model._meta.concrete_fields if not f.primary_key]


def dynamic_search_fields(model) -> list[str]:
    """Text fields of the model, including text fields on FK targets."""
    names = []
    for f in _concrete_fields(model):
        if isinstance(f, (models.CharField, models.TextField)):
            names.append(f.name)
    return names


def dynamic_filter_fields(model) -> list[str]:
    """Fields that can be used as exact query filters, e.g. ?is_visible=true."""
    names = []
    for f in model._meta.concrete_fields:
        if isinstance(f, models.JSONField):
            continue
        if f.is_relation:
            names.extend([f.name, f.attname])
        else:
            names.append(f.name)
    return names


def dynamic_ordering_fields(model) -> list[str]:
    names = []
    for f in _concrete_fields(model):
        if isinstance(f, models.JSONField) or f.is_relation:
            continue
        names.append(f.name)
    return names + ["created_at", "updated_at"]


def _to_bool(value):
    lowered = str(value).strip().lower()
    if lowered in {"true", "1", "yes", "on"}:
        return True
    if lowered in {"false", "0", "no", "off"}:
        return False
    return value


class GlobalFilterBackend(BaseFilterBackend):
    """One backend for exact filters, search and ordering.

    Query params:
      search / q        -> case-insensitive search in dynamic text fields
      ordering          -> e.g. ordering=-created_at,title
      <field>           -> exact match, e.g. is_visible=true, slug=proxy
      <field>__in       -> comma separated values, e.g. category=a,b
      <field>__icontains -> text contains, e.g. title__icontains=web
    """

    def get_spec(self, view):
        model = view.get_queryset().model
        search_fields = getattr(view, "search_fields", None)
        filter_fields = getattr(view, "filter_fields", None)
        ordering_fields = getattr(view, "ordering_fields", None)
        default_ordering = list(getattr(view, "ordering", []) or model._meta.ordering or [])
        return _Spec(
            model=model,
            search_fields=list(search_fields) if search_fields else None,
            filter_fields=list(filter_fields) if filter_fields else None,
            ordering_fields=list(ordering_fields) if ordering_fields else None,
            default_ordering=default_ordering,
        )

    def filter_queryset(self, request, queryset, view):
        spec = self.get_spec(view)
        queryset = self._apply_exact_filters(request, queryset, spec)
        queryset = self._apply_search(request, queryset, spec)
        queryset = self._apply_ordering(request, queryset, spec)
        return queryset

    def _apply_exact_filters(self, request, queryset, spec):
        allowed = set(spec.filter_fields or dynamic_filter_fields(spec.model))
        lookups = {}
        for raw_key, raw_value in request.query_params.items():
            if raw_key in RESERVED_PARAMS:
                continue
            key = raw_key
            lookup = "exact"
            if key.endswith("__in"):
                key, lookup = key[: -len("__in")], "in"
            elif key.endswith("__icontains"):
                key, lookup = key[: -len("__icontains")], "icontains"
            elif "__" in key:
                # Unknown lookup style: skip instead of raising a 500.
                continue
            if key not in allowed:
                continue
            try:
                model_field = spec.model._meta.get_field(key)
            except FieldDoesNotExist:
                continue
            value = raw_value
            if lookup == "in":
                value = [part.strip() for part in raw_value.split(",") if part.strip()]
                if isinstance(model_field, models.BooleanField):
                    value = [_to_bool(part) for part in value]
            elif isinstance(model_field, models.BooleanField):
                value = _to_bool(value)
            lookups[f"{key}__{lookup}"] = value
        if not lookups:
            return queryset
        try:
            return queryset.filter(**lookups)
        except (DjangoValidationError, ValueError, TypeError):
            raise drf_exceptions.ValidationError(
                f"Invalid filter value in query params: {', '.join(lookups)}."
            )

    def _apply_search(self, request, queryset, spec):
        term = request.query_params.get("search") or request.query_params.get("q")
        if not term:
            return queryset
        term = term.strip()
        if not term:
            return queryset
        fields = spec.search_fields or dynamic_search_fields(spec.model)
        if not fields:
            return queryset
        condition = models.Q()
        for name in fields:
            if "__" not in name and name not in {f.name for f in spec.model._meta.fields}:
                continue
            condition |= models.Q(**{f"{name}__icontains": term})
        if not condition:
            return queryset
        return queryset.filter(condition)

    def _apply_ordering(self, request, queryset, spec):
        raw = request.query_params.get("ordering")
        allowed = set(spec.ordering_fields or dynamic_ordering_fields(spec.model))
        if not raw:
            fields = spec.default_ordering
        else:
            fields = [part.strip() for part in raw.split(",") if part.strip()]
        clean = []
        for name in fields:
            bare = name.lstrip("-")
            if bare in allowed:
                clean.append(name)
        if not clean:
            clean = spec.default_ordering
        if not clean:
            return queryset
        try:
            return queryset.order_by(*clean)
        except (DjangoValidationError, FieldDoesNotExist):
            return queryset
