from django.db import models

from django_wrapper.metafields import MetaFields


class SiteSetting(MetaFields):
    key = models.SlugField(max_length=150, unique=True)
    group = models.CharField(max_length=100, blank=True)
    label = models.CharField(max_length=200, blank=True)
    value = models.JSONField(default=dict, blank=True)
    is_visible = models.BooleanField(default=True)

    class Meta:
        db_table = "website_settings"
        ordering = ["group", "key"]

    def __str__(self):
        return self.key
