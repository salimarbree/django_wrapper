from django.contrib import admin

from .models import WebsitePage


@admin.register(WebsitePage)
class WebsitePageAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "slug", "url", "is_visible", "sort_order", "created_at")
    search_fields = ("title", "slug", "url")
    list_per_page = 25
