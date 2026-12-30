from django.contrib import admin

from .models import AppDownload


@admin.register(AppDownload)
class AppDownloadAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "category", "display_version", "is_visible", "sort_order")
    search_fields = ("title", "slug", "category")
    list_per_page = 25
