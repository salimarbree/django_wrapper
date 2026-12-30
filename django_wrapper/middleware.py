"""Catch exceptions that escape non-DRF views and return the API envelope."""

import logging

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import DatabaseError
from django.http import Http404, JsonResponse

from .exceptions import format_db_error
from .responses import build_response

logger = logging.getLogger(__name__)


class GlobalExceptionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)
        except Exception as exc:  # noqa: BLE001 - last line of defense
            return self._handle(exc)

    def _handle(self, exc):
        if isinstance(exc, Http404):
            status, message = 404, "Resource not found."
        elif isinstance(exc, PermissionDenied):
            status, message = 403, str(exc) or "Permission denied."
        elif isinstance(exc, DatabaseError):
            message, status = format_db_error(exc)
            logger.warning("Database error handled by middleware: %s", message)
        else:
            logger.exception("Unhandled exception")
            status = 500
            message = f"Internal server error: {exc}" if settings.DEBUG else "Internal server error."

        return JsonResponse(build_response("error", message), status=status)
