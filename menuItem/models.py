from django.db import models

from django_wrapper.metafields import MetaFields


class NavigationItem(MetaFields):
    """A navigation link managed from the website administration."""

    title = models.CharField(max_length=150)
    location = models.CharField(max_length=50, default="desktop_header")
    group = models.CharField(max_length=150, blank=True)
    parent = models.ForeignKey(
        "self", on_delete=models.SET_NULL, null=True, blank=True, related_name="children"
    )
    url = models.CharField(max_length=500, blank=True)
    description = models.TextField(blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "menu_items"
        ordering = ["sort_order", "created_at"]

    def __str__(self):
        return self.title
