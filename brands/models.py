from django.db import models
from brand_categories.models import BrandCategorie


# Create your models here.
class Brand(models.Model):
    name = models.CharField(max_length=300)
    category = models.ForeignKey(BrandCategorie, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name