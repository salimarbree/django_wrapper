"""Uniform API response envelope used by success and error responses."""

from rest_framework.response import Response

# Automatic HTTP status code for viewset actions. Other actions use 200.
SUCCESS_STATUS_CODES = {
    "create": 201,
}


def build_response(status, message, data=None, pagination=None):
    return {
        "status": status,
        "message": message,
        "data": data,
        "pagination": pagination,
    }


def success_response(
    message="Success.",
    data=None,
    status_code=200,
    pagination=None,
    headers=None,
    action=None,
):
    """Return a success envelope. Pass only the message to use the default code."""
    if status_code is None:
        status_code = SUCCESS_STATUS_CODES.get(action, 200)
    return Response(
        build_response("success", message, data=data, pagination=pagination),
        status=status_code,
        headers=headers,
    )


def error_response(message="Something went wrong.", status_code=400, data=None, pagination=None, headers=None):
    return Response(
        build_response("error", message, data=data, pagination=pagination),
        status=status_code,
        headers=headers,
    )
