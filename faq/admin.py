from django.contrib import admin

from .models import FAQ


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("question", "category", "is_visible", "sort_order")
    search_fields = ("question", "answer")
    list_per_page = 25
