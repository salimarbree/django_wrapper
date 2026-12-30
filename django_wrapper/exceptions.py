"""Global API exception handler and PostgreSQL error translation."""

import logging
import re

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import DatabaseError, IntegrityError, OperationalError
from django.http import Http404
from rest_framework import exceptions as drf_exceptions
from rest_framework.views import exception_handler as drf_exception_handler
from rest_framework_simplejwt.exceptions import TokenError

from .responses import error_response

logger = logging.getLogger(__name__)


class DatabaseAPIException(drf_exceptions.APIException):
    status_code = 500
    default_detail = "Database error."
    default_code = "database_error"

    def __init__(self, detail=None, status_code=None, code=None):
        if status_code is not None:
            self.status_code = status_code
        super().__init__(detail or self.default_detail, code=code or self.default_code)


def format_db_error(exc):
    """Return (message, http_status) with a readable PostgreSQL error in message."""
    cause = exc.__cause__
    diag = getattr(cause, "diag", None) if cause is not None else None
    pgcode = getattr(cause, "pgcode", None) or getattr(cause, "sqlstate", None)

    def diag_value(name):
        return getattr(diag, name, None) if diag is not None else None

    primary = diag_value("message_primary")
    detail = diag_value("message_detail")
    table = diag_value("table_name")
    column = diag_value("column_name")
    raw = primary or str(exc)

    if isinstance(exc, OperationalError):
        return f"Database connection error: {raw}", 503

    if pgcode == "23505":
        if not column and detail:
            match = re.search(r"Key \(([^)]+)\)", detail)
            if match:
                column = match.group(1)
        if column and table:
            return f"Duplicate value for '{column}' in '{table}'. This record already exists.", 409
        if column:
            return f"Duplicate value for '{column}'. This record already exists.", 409
        return f"Duplicate record: {raw}", 409
    if pgcode == "23502":
        if column:
            return f"'{column}' is required and cannot be empty.", 400
        return f"Required value is missing: {raw}", 400
    if pgcode == "23503":
        return f"Related record is missing or still in use: {detail or raw}", 400
    if pgcode == "23514":
        return f"Value violates a database rule: {detail or raw}", 400
    if pgcode == "22001":
        if column:
            return f"Value for '{column}' is too long.", 400
        return f"Value is too long: {raw}", 400
    if pgcode and pgcode.startswith("22"):
        return f"Invalid value format: {raw}", 400

    if isinstance(exc, IntegrityError):
        return f"Database integrity error: {raw}", 400
    return f"Database error: {raw}", 500


def database_api_exception(exc):
    message, status_code = format_db_error(exc)
    return DatabaseAPIException(message, status_code=status_code)


def _plain(value):
    if isinstance(value, dict):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return str(value)


def _flatten_errors(detail, prefix=""):
    parts = []
    if isinstance(detail, dict):
        for key, value in detail.items():
            label = f"{prefix}.{key}" if prefix else str(key)
            parts.extend(_flatten_errors(value, label))
    elif isinstance(detail, (list, tuple)):
        for item in detail:
            parts.extend(_flatten_errors(item, prefix))
    else:
        text = str(detail)
        parts.append(f"{prefix}: {text}" if prefix else text)
    return parts


def api_exception_handler(exc, context):
    """Convert every exception to the same {status, message, data, pagination} shape."""
    if isinstance(exc, DatabaseAPIException):
        logger.warning("Database error handled: %s", exc.detail)
        return error_response(str(exc.detail), exc.status_code)

    if isinstance(exc, (IntegrityError, DatabaseError)):
        message, status_code = format_db_error(exc)
        logger.warning("Database error handled: %s", message)
        return error_response(message, status_code)

    if isinstance(exc, drf_exceptions.ValidationError):
        message = "; ".join(_flatten_errors(exc.detail)) or "Validation failed."
        return error_response(message, 400, data=_plain(exc.detail))

    if isinstance(exc, DjangoValidationError):
        data = _plain(exc.message_dict) if hasattr(exc, "error_dict") else _plain(exc.messages)
        message = "; ".join(exc.messages) or "Validation failed."
        return error_response(message, 400, data=data)

    if isinstance(exc, TokenError):
        return error_response(
            str(exc), 401, headers={"WWW-Authenticate": 'Bearer realm="api"'}
        )

    if isinstance(exc, Http404):
        return error_response("Resource not found.", 404)

    if isinstance(exc, PermissionDenied):
        return error_response(str(exc) or "Permission denied.", 403)

    if isinstance(exc, drf_exceptions.APIException):
        response = drf_exception_handler(exc, context)
        status_code = response.status_code if response is not None else exc.status_code
        message = "; ".join(_flatten_errors(exc.detail)) or "Request failed."
        auth_header = response.headers.get("WWW-Authenticate") if response is not None else None
        headers = {"WWW-Authenticate": auth_header} if auth_header else None
        return error_response(
            message, status_code, data=_plain(exc.detail), headers=headers
        )

    logger.exception("Unhandled API exception")
    message = f"Internal server error: {exc}" if settings.DEBUG else "Internal server error."
    return error_response(message, 500)
