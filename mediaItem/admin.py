from django.contrib import admin

from .models import MediaItem


@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "media_type", "category", "is_visible")
    search_fields = ("title", "alt_text", "category")
    list_per_page = 25
