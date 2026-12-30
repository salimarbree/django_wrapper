from django.contrib import admin

from .models import PortfolioProject


@admin.register(PortfolioProject)
class PortfolioProjectAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "category", "is_visible", "sort_order")
    search_fields = ("title", "slug", "category")
    list_per_page = 25
