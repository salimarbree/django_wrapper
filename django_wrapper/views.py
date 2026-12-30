from django.http import JsonResponse

from .responses import build_response


def _error_json(message, status):
    return JsonResponse(build_response("error", message), status=status)


def bad_request(request, exception=None):
    return _error_json("Bad request.", 400)


def permission_denied(request, exception=None):
    return _error_json("Permission denied.", 403)


def page_not_found(request, exception=None):
    return _error_json("Resource not found.", 404)


def server_error(request):
    return _error_json("Internal server error.", 500)
