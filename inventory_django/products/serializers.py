from rest_framework import serializers
from .models import Product
from categories.models import Category

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source='category.name',   # pulls from related model
        read_only=True
    )

    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'category', 'category_name', 'quantity', 'price']