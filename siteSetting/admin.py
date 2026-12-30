from django.contrib import admin

from .models import SiteSetting


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("key", "group", "label", "is_visible")
    search_fields = ("key", "label")
    list_per_page = 25
