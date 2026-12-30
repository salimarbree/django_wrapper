from functools import wraps

from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

# Audit fields added by MetaFields. They are always read-only.
AUDIT_FIELDS = ("id", "created_at", "updated_at", "created_by")


def _to_validation_error(exc):
    if isinstance(exc, DjangoValidationError):
        return serializers.ValidationError(serializers.as_serializer_error(exc))
    message = exc.args[0] if getattr(exc, "args", None) else "Invalid value."
    return serializers.ValidationError(
        serializers.as_serializer_error(serializers.ValidationError(str(message)))
    )


def wrap_validation(func):
    """Wrap a serializer validate method or validator function.

    Django ValidationError and ValueError are converted to DRF ValidationError,
    so the global error handler returns the standard error envelope.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (DjangoValidationError, ValueError) as exc:
            raise _to_validation_error(exc) from exc

    return wrapper


class ValidationMixin:
    """Serializer mixin. Wraps every validation error automatically."""

    @wrap_validation
    def run_validation(self, data=serializers.empty):
        return super().run_validation(data)


class MetaFieldsSerializer(ValidationMixin, serializers.ModelSerializer):
    """Base serializer for every model that inherits MetaFields.

    Set `fields = []` (or leave it out) to get all model fields automatically.
    Put field names in `fields = [...]` to choose custom fields.
    The audit fields are read-only and come first in automatic mode.
    """

    class Meta:
        fields = "__all__"
        read_only_fields = list(AUDIT_FIELDS)

    def get_field_names(self, declared_fields, info):
        meta_fields = getattr(self.Meta, "fields", None)
        # A non-empty custom list returns exactly those fields.
        if isinstance(meta_fields, (list, tuple)) and meta_fields:
            return super().get_field_names(declared_fields, info)

        # Empty list or "__all__": audit fields, all model fields, declared fields.
        names = []

        def add(name):
            if name not in names:
                names.append(name)

        for name in AUDIT_FIELDS:
            add(name)
        for name in info.fields:
            add(name)
        for name in declared_fields:
            add(name)
        for name in info.forward_relations:
            add(name)
        return names
