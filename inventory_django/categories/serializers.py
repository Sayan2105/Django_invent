from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(read_only=True)  # from annotate()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'products_count']