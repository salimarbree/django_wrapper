from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "category", "icon_name", "is_visible", "sort_order")
    search_fields = ("title", "category", "url_slug")
    list_per_page = 25
