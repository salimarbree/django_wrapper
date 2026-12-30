"""Base ModelViewSet classes for public and private API endpoints."""

from django.db import DatabaseError, transaction
from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from authentication.permissions import RolePermission

from .exceptions import database_api_exception
from .filters import GlobalFilterBackend
from .pagination import StandardPagination
from .responses import SUCCESS_STATUS_CODES, success_response


class BaseModelViewSet(viewsets.ModelViewSet):
    """Common ModelViewSet logic for every API endpoint.

    Every action returns {status, message, data, pagination}.
    PostgreSQL errors are caught and shown in message.
    No try/except is needed in child views.
    """

    pagination_class = StandardPagination
    filter_backends = [GlobalFilterBackend]
    permission_classes = [IsAuthenticated]
    # Lists show the newest records first. Use ?ordering= to change it.
    ordering = ["-created_at"]

    def _run_db(self, action):
        try:
            with transaction.atomic():
                return action()
        except DatabaseError as exc:
            raise database_api_exception(exc) from exc

    def success(self, message="Success.", data=None, pagination=None, status_code=None):
        """Return a success envelope with the status code of the current action."""
        if status_code is None:
            status_code = SUCCESS_STATUS_CODES.get(self.action, 200)
        return success_response(
            message,
            data=data,
            status_code=status_code,
            pagination=pagination,
        )

    def perform_create(self, serializer):
        extra = {}
        user = getattr(self.request, "user", None)
        if (
            user is not None
            and user.is_authenticated
            and "created_by" in serializer.fields
        ):
            extra["created_by"] = user
        serializer.save(**extra)

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.success(
                "Records retrieved successfully.",
                data=serializer.data,
                pagination=self.paginator.get_pagination_data(),
            )
        serializer = self.get_serializer(queryset, many=True)
        return self.success("Records retrieved successfully.", data=serializer.data)

    def retrieve(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object())
        return self.success("Record retrieved successfully.", data=serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self._run_db(lambda: self.perform_create(serializer))
        return self.success("Record created successfully.", data=serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self._run_db(lambda: self.perform_update(serializer))
        if getattr(instance, "_prefetched_objects_cache", None):
            instance._prefetched_objects_cache = {}
        return self.success("Record updated successfully.", data=serializer.data)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self._run_db(lambda: self.perform_destroy(instance))
        return self.success("Record deleted successfully.")


class PrivateModelViewSet(BaseModelViewSet):
    """Admin endpoint: login is required and the user role must allow the action.

    viewer  -> list and retrieve
    editor  -> list, retrieve, create, update, destroy
    admin   -> everything
    """

    permission_classes = [IsAuthenticated, RolePermission]


class PublicModelViewSet(BaseModelViewSet):
    """Public endpoint: no login, read-only, and hidden records are excluded."""

    permission_classes = [AllowAny]
    http_method_names = ["get", "head", "options"]

    def get_queryset(self):
        queryset = super().get_queryset()
        field_names = {field.name for field in queryset.model._meta.fields}
        # Hidden records are excluded from lists and from detail URLs.
        if "is_visible" in field_names:
            queryset = queryset.filter(is_visible=True)
        return queryset
