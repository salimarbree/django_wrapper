from django.db import models

from django_wrapper.metafields import MetaFields


class AppDownload(MetaFields):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.CharField(max_length=150, blank=True)
    detailed_description = models.TextField(blank=True)
    link_url = models.CharField(max_length=500, blank=True)
    button_label = models.CharField(max_length=150, blank=True)
    display_availability = models.CharField(max_length=50, blank=True)
    display_version = models.CharField(max_length=100, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_downloads"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
