from django.db import models
from categories.models import Category
from brands.models import Brand
from suppliers.models import Supplier


class Product(models.Model):
    title = models.CharField(max_length=300)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='product')
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='products')
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT, related_name='products')
    quantity = models.IntegerField(default=0)
    cost_price = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    seller_price = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    serial_number = models.TextField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title