from django.contrib import admin
from . import models

# Register your models here.
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'hourly_rate', 'hours', 'total_service', 'description', 'comments',)
    search_fields = ('name',)

admin.site.register(models.Service, ServiceAdmin) 