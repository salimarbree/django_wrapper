from django.contrib import admin

from .models import Office


@admin.register(Office)
class OfficeAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("name", "location", "phone", "email", "is_visible")
    search_fields = ("name", "location", "email")
    list_per_page = 25
