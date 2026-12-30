from django.contrib.auth.models import AbstractUser
from django.db import models

from django_wrapper.metafields import MetaFields


class User(MetaFields, AbstractUser):
    """Custom user model. Login is with the username. Roles are auth groups."""

    email = models.EmailField("email address", unique=True)

    class Meta:
        db_table = "users"
        ordering = ["-date_joined"]

    def __str__(self):
        return self.username
