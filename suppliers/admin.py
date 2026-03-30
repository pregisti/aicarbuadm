from django.contrib import admin
from . import models


class SupplierdAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'description',)
    search_fields = ('name',)

admin.site.register(models.Supplier, SupplierdAdmin)