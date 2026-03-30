from django.contrib import admin
from . import models
# Register your models here.

class BudgetAdmin(admin.ModelAdmin):
    #list_display = ( 'partner_name', 'partner_cnpj', 'partner_category', 'number_os', 'status', 'client', 'cars', 'services', 'products', 
    #                 'employee', 'total_services', 'total_products', 'total_os', 'comments',)
    list_display = ('number_os', 'partner_name', 'partner_cnpj', 'partner_category', 'status', 'total_services', 'total_products', 'total_os', 'comments','plates', 'client', )#'products', 'services',)
    search_fields = ('number_os',)

admin.site.register(models.Budget, BudgetAdmin) 