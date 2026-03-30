from django.contrib import admin
from . import models
# Register your models here.

class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'sex', 'cpf_cnpj', 'celphone', 'phone', 'email', 'street', 'number', 'district', 'city', 'state', 'zipcode', 'latitude', 'longitude', 'comments','partner_cnpj',)
    search_fields = ('name',)

admin.site.register(models.Client, ClientAdmin) 