from django.contrib import admin
from . import models

# Register your models here.
class Payment_MethodAdimin(admin.ModelAdmin):
    list_display = ('name', 'description',)
    search_fields = ('name',)

admin.site.register(models.PayMent_Method, Payment_MethodAdimin)