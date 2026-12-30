from django.db import models

from django_wrapper.metafields import MetaFields


class Tutorial(MetaFields):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.CharField(max_length=150, blank=True)
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    cover_image_url = models.CharField(max_length=500, blank=True)
    link_url = models.CharField(max_length=500, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_tutorials"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
