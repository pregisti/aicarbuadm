from django.contrib import admin
from . import models


class InsuranceQuotesAdmin(admin.ModelAdmin):
    #cls = models.JSONField(blank=True, null=True)
    list_display = ('proposal_number', "plates", 'name', 'cpf', 'status', 'quote_value', 'insurer', 'response_data', 'created_at', )
    search_fields = ('proposal_number',)

admin.site.register(models.InsuranceQuote, InsuranceQuotesAdmin)
