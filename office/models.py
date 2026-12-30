from django.db import models

from django_wrapper.metafields import MetaFields


class Office(MetaFields):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_offices"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.name
