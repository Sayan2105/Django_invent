from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from users.permissions import IsAdmin, IsManager, IsStaff
from django.shortcuts import get_object_or_404
from .models import StockMovement
from products.models import Product
from .serializers import StockMovementSerializer
from rest_framework.filters import SearchFilter, OrderingFilter

# Create your views here.
class StockViewSet(ModelViewSet):
    queryset = StockMovement.objects.select_related('product', 'product__category', 'user')
    serializer_class = StockMovementSerializer

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['product__name']

    ordering_fields = ['created_at', 'quantity']
    ordering = ['-created_at']

    def get_permissions(self):
        if(self.action in ['stock_in', 'stock_out']):
            return [IsStaff()]
        return [IsAdmin()]

    def process_stock(self, product, quantity, movement_type, user):
    
        if movement_type == 'out' and product.quantity < quantity:
            return Response({ "status" : "error" , "message": "Insufficient stock"}, status=400)

        if movement_type == 'in':
            product.quantity += quantity
        else:
            product.quantity -= quantity

        product.save()

        StockMovement.objects.create(
            product=product,
            user=user,
            type=movement_type,
            quantity=quantity
        )

        return Response({"status" : "success" , "message": f"Stock {movement_type} successful"})


# Stock_in
    @action(detail=False, methods=['post'])
    @transaction.atomic
    def stock_in(self, request):
        serializer = StockMovementSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product = get_object_or_404(
            Product.objects.select_for_update(),
            id=serializer.validated_data['product'].id
        )

        quantity = serializer.validated_data['quantity']

        return self.process_stock(product, quantity, 'in', request.user)

# Stock_out
    @action(detail=False, methods=['post'])
    @transaction.atomic
    def stock_out(self, request):
        serializer = StockMovementSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product = get_object_or_404(
            Product.objects.select_for_update(),
            id=serializer.validated_data['product'].id
        )

        quantity = serializer.validated_data['quantity']

        return self.process_stock(product, quantity, 'out', request.user)

