from django.contrib import admin
from . import models


class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'quantity', 'cost_price', 'seller_price', 'serial_number','description',)
    search_fields = ('title',)

admin.site.register(models.Product, ProductAdmin)