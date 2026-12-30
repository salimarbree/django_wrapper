from django.db import models

from django_wrapper.metafields import MetaFields


class FAQ(MetaFields):
    question = models.CharField(max_length=500)
    answer = models.TextField(blank=True)
    category = models.CharField(max_length=150, blank=True)
    is_visible = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_faqs"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.question
