from django.contrib.auth import get_user_model
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from authentication.permissions import IsAdminRole
from authentication.roles import user_role
from django_wrapper.viewsets import BaseModelViewSet

from .serializers import UserAdminSerializer

User = get_user_model()


class UserViewSet(BaseModelViewSet):
    """Admin-only user management. Delete deactivates the account."""

    queryset = User.objects.prefetch_related("groups").order_by("-date_joined")
    serializer_class = UserAdminSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]

    def perform_destroy(self, instance):
        if instance.pk == self.request.user.pk:
            raise ValidationError({"detail": "You cannot delete your own account."})
        if user_role(instance) == "admin":
            other_admins = (
                User.objects.filter(groups__name="admin", is_active=True)
                .exclude(pk=instance.pk).exists()
            )
            other_superusers = (
                User.objects.filter(is_superuser=True, is_active=True)
                .exclude(pk=instance.pk).exists()
            )
            if not (other_admins or other_superusers):
                raise ValidationError(
                    {"detail": "At least one active admin must remain."}
                )
        instance.is_active = False
        instance.save(update_fields=["is_active"])
