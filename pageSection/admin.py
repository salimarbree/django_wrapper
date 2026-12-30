from django.contrib import admin

from .models import PageSection


@admin.register(PageSection)
class PageSectionAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("name", "page", "section_type", "is_visible", "sort_order")
    search_fields = ("name", "heading")
    list_per_page = 25
