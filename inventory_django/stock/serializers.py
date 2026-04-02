from rest_framework import serializers
from .models import StockMovement

class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than 0")
        return value

    class Meta:
        model = StockMovement
        fields = ['id', 'product', 'product_name', 'user', 'user_name', 'type', 'quantity', 'note', 'created_at']
        read_only_fields = ['user', 'created_at', 'type']