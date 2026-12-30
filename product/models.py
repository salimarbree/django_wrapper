from django.db import models

from django_wrapper.metafields import MetaFields


class Product(MetaFields):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.CharField(max_length=150, blank=True)
    short_description = models.TextField(blank=True)
    detailed_description = models.TextField(blank=True)
    cover_image_url = models.CharField(max_length=500, blank=True)
    image_alt = models.CharField(max_length=255, blank=True)
    pricing_model = models.CharField(max_length=50, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    currency = models.CharField(max_length=10, default="USD")
    billing_interval = models.CharField(max_length=50, blank=True)
    pricing_note = models.CharField(max_length=255, blank=True)
    display_availability = models.CharField(max_length=50, default="demo_content")
    items = models.JSONField(default=list, blank=True)
    link_url = models.CharField(max_length=500, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_products"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
