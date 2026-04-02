from django.db import models
from products.models import Product
from django.conf import settings

class StockMovement(models.Model):
    TYPES = [
        ('in', 'Stock In'),
        ('out', 'Stock Out'),
    ]
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='movements'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # always reference user this way
        on_delete=models.CASCADE,
        related_name='movements'
    )
    type = models.CharField(max_length=3, choices=TYPES)
    quantity = models.IntegerField()
    note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type} - {self.product.name} ({self.quantity})"