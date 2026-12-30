from django.contrib.auth import get_user_model
from rest_framework import serializers

from authentication.roles import ROLES, assign_role, user_role
from authentication.serializers import check_password_strength, validate_email_unique
from django_wrapper.serializers import ValidationMixin

User = get_user_model()


class UserAdminSerializer(ValidationMixin, serializers.ModelSerializer):
    """Admin user management. Accepts a role name and a password."""

    role = serializers.SerializerMethodField()
    password = serializers.CharField(
        write_only=True, required=False, trim_whitespace=False,
        style={"input_type": "password"},
    )

    class Meta:
        model = User
        fields = [
            "id", "username", "email", "first_name", "last_name", "password",
            "role", "is_active", "is_staff", "last_login", "date_joined",
        ]
        read_only_fields = ["id", "is_staff", "last_login", "date_joined"]

    def get_role(self, obj):
        return user_role(obj)

    def validate_email(self, value):
        return validate_email_unique(value, self.instance)

    def validate(self, attrs):
        attrs = super().validate(attrs)
        raw_role = self.initial_data.get("role") if hasattr(self, "initial_data") else None
        role = None
        if raw_role not in (None, ""):
            if raw_role not in ROLES:
                raise serializers.ValidationError(
                    {"role": "Invalid role. Use viewer, editor or admin."}
                )
            role = raw_role

        password = attrs.get("password")
        if self.instance is None and not password:
            raise serializers.ValidationError({"password": "This field is required."})
        if password:
            check_password_strength(password, self.instance)

        if self.instance is not None:
            actor = getattr(self.context.get("request"), "user", None)
            self._check_self_change(actor, role, attrs.get("is_active"))
            self._check_last_admin(role, attrs.get("is_active"))

        self._requested_role = role
        return attrs

    def _check_self_change(self, actor, role, is_active):
        if actor is None or actor.pk != self.instance.pk:
            return
        if is_active is False:
            raise serializers.ValidationError(
                {"is_active": "You cannot deactivate your own account."}
            )
        if role is not None and role != "admin" and not self.instance.is_superuser:
            raise serializers.ValidationError(
                {"role": "You cannot remove your own admin role."}
            )

    def _check_last_admin(self, role, is_active):
        if user_role(self.instance) != "admin":
            return
        losing_admin = (role is not None and role != "admin") or is_active is False
        if not losing_admin:
            return
        other_admins = (
            User.objects.filter(groups__name="admin", is_active=True)
            .exclude(pk=self.instance.pk).exists()
        )
        other_superusers = (
            User.objects.filter(is_superuser=True, is_active=True)
            .exclude(pk=self.instance.pk).exists()
        )
        if not (other_admins or other_superusers):
            raise serializers.ValidationError(
                {"role": "At least one active admin must remain."}
            )

    def create(self, validated_data):
        role = getattr(self, "_requested_role", None) or "viewer"
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.is_staff = role == "admin"
        user.save()
        assign_role(user, role)
        return user

    def update(self, instance, validated_data):
        role = getattr(self, "_requested_role", None)
        password = validated_data.pop("password", None)
        for field, value in validated_data.items():
            setattr(instance, field, value)
        if password:
            instance.set_password(password)
        if role is not None and not instance.is_superuser:
            assign_role(instance, role)
            instance.is_staff = role == "admin"
        instance.save()
        return instance
