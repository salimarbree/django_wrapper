from django.db import models

from django_wrapper.metafields import MetaFields


class Integration(MetaFields):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)
    icon_name = models.CharField(max_length=100, blank=True)
    link_url = models.CharField(max_length=500, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_integrations"
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name
