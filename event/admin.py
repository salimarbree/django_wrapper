from django.contrib import admin

from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "location", "event_date", "is_visible")
    search_fields = ("title", "location")
    list_per_page = 25
