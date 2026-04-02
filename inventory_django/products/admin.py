from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'category', 'quantity', 'price']
    list_filter = ['category', 'name']
    search_fields = ['name', 'sku']