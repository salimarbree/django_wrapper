from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from django_wrapper.serializers import ValidationMixin

from .roles import assign_role, user_role

User = get_user_model()


def validate_email_unique(email, exclude_user=None):
    if not email:
        return email
    queryset = User.objects.filter(email__iexact=email)
    if exclude_user is not None:
        queryset = queryset.exclude(pk=exclude_user.pk)
    if queryset.exists():
        raise serializers.ValidationError("A user with this email already exists.")
    return email


def check_password_strength(password, user=None):
    try:
        validate_password(password, user)
    except DjangoValidationError as exc:
        raise serializers.ValidationError({"password": list(exc.messages)})


class UserSerializer(ValidationMixin, serializers.ModelSerializer):
    """Read-only user data for login and profile responses."""

    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id", "username", "email", "first_name", "last_name", "role",
            "is_active", "is_staff", "last_login", "date_joined",
        ]
        read_only_fields = [
            "id", "username", "email", "first_name", "last_name",
            "is_active", "is_staff", "last_login", "date_joined",
        ]

    def get_role(self, obj):
        return user_role(obj)


class ProfileSerializer(UserSerializer):
    """A user can change their own name and email only."""

    class Meta(UserSerializer.Meta):
        read_only_fields = [
            "id", "username", "is_active", "is_staff", "last_login", "date_joined",
        ]

    def validate_email(self, value):
        return validate_email_unique(value, self.instance)


class RegisterSerializer(ValidationMixin, serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, trim_whitespace=False, style={"input_type": "password"}
    )

    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "password"]

    def validate_email(self, value):
        return validate_email_unique(value)

    def validate(self, attrs):
        attrs = super().validate(attrs)
        candidate = User(
            username=attrs.get("username", ""),
            email=attrs.get("email", ""),
            first_name=attrs.get("first_name", ""),
            last_name=attrs.get("last_name", ""),
        )
        check_password_strength(attrs["password"], candidate)
        return attrs

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        assign_role(user, "viewer")
        return user


class LoginSerializer(ValidationMixin, TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user_role(user)
        token["username"] = user.username
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        data["user"] = UserSerializer(self.user).data
        return data


class ChangePasswordSerializer(ValidationMixin, serializers.Serializer):
    old_password = serializers.CharField(write_only=True, trim_whitespace=False)
    new_password = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate_old_password(self, value):
        user = self.context["request"].user
        if not user.check_password(value):
            raise serializers.ValidationError("Old password is incorrect.")
        return value

    def validate(self, attrs):
        user = self.context["request"].user
        if attrs["old_password"] == attrs["new_password"]:
            raise serializers.ValidationError(
                {"new_password": "New password must be different from the old password."}
            )
        check_password_strength(attrs["new_password"], user)
        return attrs

    def save(self):
        from rest_framework_simplejwt.token_blacklist.models import (
            BlacklistedToken,
            OutstandingToken,
        )

        user = self.context["request"].user
        user.set_password(self.validated_data["new_password"])
        user.save(update_fields=["password"])
        # Log out all sessions of this user after a password change.
        for outstanding in OutstandingToken.objects.filter(user=user):
            BlacklistedToken.objects.get_or_create(token=outstanding)
        return user

