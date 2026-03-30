from django.contrib import admin
from . import models

class PromoAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'description', 'discount_type', 'discount_value', 'start_date', 'end_date', 'active', 'applicable_services', 'applicable_products', 'partner_name', 'partner_cnpj', 'partner_category', 
                    'elibilility', 'promo_code', 'usage_limit_per_customer', 'total_usage_limit', 'banner', 'priority', 'created_at', )
    search_fields = ('name',)

    def list_partners(self, obj):
        return ", ".join([p.name for p in obj.participating_partners.all()])
    list_partners.short_description = "Oficinas Participantes"

    def list_products(self, obj):
        return ", ".join([p.name for p in obj.applicable_products.all()])
    list_products.short_description = "Produtos Disponíveis"


admin.site.register(models.PromoCampaign, PromoAdmin) 