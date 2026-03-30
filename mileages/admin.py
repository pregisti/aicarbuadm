from django.contrib import admin
from . import models


class MileagesAdmin(admin.ModelAdmin) :
    list_display = ('car', 'mileage', 'date', 'source',)
    search_fields = ('car.plates',)

admin.site.register(models.MileageHistory, MileagesAdmin)