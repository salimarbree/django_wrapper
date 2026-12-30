from django.db import models

from django_wrapper.metafields import MetaFields
from websitePage.models import WebsitePage


class PageSection(MetaFields):
    page = models.ForeignKey(WebsitePage, on_delete=models.CASCADE, related_name="sections")
    name = models.CharField(max_length=150)
    section_type = models.CharField(max_length=100, blank=True)
    heading = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    small_heading = models.CharField(max_length=255, blank=True)
    button_text = models.CharField(max_length=150, blank=True)
    list_items = models.JSONField(default=list, blank=True)
    image_url = models.CharField(max_length=500, blank=True)
    image_alt = models.CharField(max_length=255, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_page_sections"
        ordering = ["sort_order", "created_at"]

    def __str__(self):
        return f"{self.page.title} - {self.name}"
