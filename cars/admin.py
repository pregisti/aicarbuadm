from django.contrib import admin
from . import models

# Register your models here.
class CarAdmin(admin.ModelAdmin) :
    list_display = ('plates', 'renavan', 'chassi', 'brand', 'model', 'year_factory', 'year_model', 'color', 'motor', 'fuel', 'category', 'km', 'comments',)
    search_fields = ('plates',)

admin.site.register(models.Car, CarAdmin) 