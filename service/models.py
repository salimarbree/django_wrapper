from django.db import models

from django_wrapper.metafields import MetaFields


class Service(MetaFields):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=150, blank=True)
    short_description = models.TextField(blank=True)
    detailed_description = models.TextField(blank=True)
    items = models.JSONField(default=list, blank=True)
    display_availability = models.CharField(max_length=50, default="information_only")
    icon_name = models.CharField(max_length=100, blank=True)
    url_slug = models.SlugField(max_length=200, blank=True)
    link_url = models.CharField(max_length=500, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_services"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
