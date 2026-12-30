from django.db import models

from django_wrapper.metafields import MetaFields


class BrowserPlan(MetaFields):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    short_description = models.TextField(blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    currency = models.CharField(max_length=10, default="USD")
    billing_interval = models.CharField(max_length=50, default="monthly")
    items = models.JSONField(default=list, blank=True)
    display_availability = models.CharField(max_length=50, default="proposed")
    is_featured = models.BooleanField(default=False)
    is_enabled = models.BooleanField(default=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_browser_plans"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
