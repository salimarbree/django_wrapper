from django.db import models

from django_wrapper.metafields import MetaFields


class WebsitePage(MetaFields):
    """A page managed from the ZGS website administration."""

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    url = models.CharField(max_length=255, blank=True)
    heading = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_pages"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
