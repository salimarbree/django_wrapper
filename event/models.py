from django.db import models

from django_wrapper.metafields import MetaFields


class Event(MetaFields):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    event_date = models.DateField(null=True, blank=True)
    cover_image_url = models.CharField(max_length=500, blank=True)
    link_url = models.CharField(max_length=500, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_events"
        ordering = ["sort_order", "-event_date"]

    def __str__(self):
        return self.title
