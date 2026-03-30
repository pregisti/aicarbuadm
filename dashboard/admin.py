from django.contrib import admin
from . import models


class DashboardAdmin(admin.ModelAdmin):
    list_display = ('car', 'last_budget', 'last_alert', 'last_mileage', 'total_budgets', 'total_alerts', 'total_mileage', 'next_maintenance_date', 'next_mileage_alert', )
    search_fields = ('car',)

admin.site.register(models.Dashboard, DashboardAdmin) 
