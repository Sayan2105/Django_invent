from rest_framework.viewsets import ModelViewSet
from .models import Product
from .serializers import ProductSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from users.permissions import IsAdmin, IsManager, IsStaff

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.select_related('category')
    serializer_class = ProductSerializer

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'sku']
    ordering_fields = ['name', 'price', 'quantity', 'sku']
    ordering = ['name']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsStaff()]
        else if self.action in ['update', 'create']:
            return [IsManager()]
        return [IsAdmin()]

