from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    readonly_fields = ("id", "created_at", "updated_at", "created_by")
    list_display = ("title", "category", "pricing_model", "amount", "currency", "is_visible")
    search_fields = ("title", "slug", "category")
    list_per_page = 25
