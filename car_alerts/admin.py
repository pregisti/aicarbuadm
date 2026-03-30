from django.contrib import admin
from . import models


class CarAlertsAdmin(admin.ModelAdmin):
    list_display = ('car', 'alert_type', 'severity', 'message', 'due_date', 'status',)
    search_fields = ('car.plates',)

admin.site.register(models.CarAlert, CarAlertsAdmin) 