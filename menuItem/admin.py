from django.contrib import admin

from .models import NavigationItem


@admin.register(NavigationItem)
class NavigationItemAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "location", "group", "url", "is_visible", "sort_order")
    list_filter = ("location", "is_visible")
    search_fields = ("title", "group", "url")
    list_per_page = 25
