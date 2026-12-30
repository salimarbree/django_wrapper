from django.db import models

from django_wrapper.metafields import MetaFields


class MediaItem(MetaFields):
    title = models.CharField(max_length=200)
    media_type = models.CharField(max_length=50, default="image")
    file_url = models.CharField(max_length=500, blank=True)
    original_url = models.CharField(max_length=500, blank=True)
    alt_text = models.CharField(max_length=255, blank=True)
    category = models.CharField(max_length=150, blank=True)
    caption = models.TextField(blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_media"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
