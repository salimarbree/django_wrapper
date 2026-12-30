from rest_framework.permissions import BasePermission, SAFE_METHODS

ACTION_PERMISSIONS = {
    "list": "view",
    "retrieve": "view",
    "create": "add",
    "update": "change",
    "partial_update": "change",
    "destroy": "delete",
}


class IsAdminRole(BasePermission):
    """Only an admin group member or a superuser can pass."""

    message = "Only an administrator can do this."

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and (user.is_superuser or user.groups.filter(name="admin").exists())
        )


class RolePermission(BasePermission):
    """Map viewset actions to Django model permissions of the user's role."""

    message = "You do not have permission to perform this action."

    def has_permission(self, request, view):
        user = request.user
        if not (user and user.is_authenticated):
            return False
        if user.is_superuser:
            return True

        model = view.get_queryset().model
        action = getattr(view, "action", None)
        if action is None:
            action = "list" if request.method in SAFE_METHODS else "update"
        kind = ACTION_PERMISSIONS.get(action)
        if kind is None:
            return user.groups.filter(name="admin").exists()
        perm = f"{model._meta.app_label}.{kind}_{model._meta.model_name}"
        return user.has_perm(perm)
