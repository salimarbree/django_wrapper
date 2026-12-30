from django.contrib import admin

from .models import Technology


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("name", "category", "is_visible", "sort_order")
    search_fields = ("name", "category")
    list_per_page = 25
