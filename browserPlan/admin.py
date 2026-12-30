from django.contrib import admin

from .models import BrowserPlan


@admin.register(BrowserPlan)
class BrowserPlanAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "amount", "currency", "billing_interval", "is_featured", "is_visible")
    search_fields = ("title", "slug")
    list_per_page = 25
