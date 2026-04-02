from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ModelViewSet
from .models import StockMovement
from .serializers import StockMovementSerializer

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer