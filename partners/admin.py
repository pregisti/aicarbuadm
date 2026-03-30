from django.contrib import admin
from . import models


class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'fantasy_name', 'cnpj', 'cnae', 'category', 'type', 'street', 'number', 'district', 'city', 'state', 'zip_code', 'latitude', 'longitude', 'phone', 'e_mail', 'site', 'description', 'status', 'contact',)
    search_fields = ('name',)

admin.site.register(models.Partner, PartnerAdmin)