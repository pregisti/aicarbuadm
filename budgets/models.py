from django.db import models
from django.utils import timezone



class Budget(models.Model):


    number_os = models.CharField(max_length=50, unique=True)
    partner_name = models.CharField(max_length=255)
    partner_cnpj = models.CharField(max_length=18)
    partner_category = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    total_services = models.DecimalField(max_digits=10, decimal_places=2)
    total_products = models.DecimalField(max_digits=10, decimal_places=2)
    total_os = models.DecimalField(max_digits=10, decimal_places=2)
    comments = models.TextField(blank=True, null=True)

    # Adicionando os novos campos como JSONField
    plates = models.CharField(max_length=8, blank=True, null=True)
    client = models.JSONField(blank=True, null=True)
    products = models.JSONField(blank=True, null=True)
    services = models.JSONField(blank=True, null=True)
    next_maintenance_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

    class Meta:
        ordering= ['number_os']

    def __str__(self):
        return f"{self.number_os} - {self.plates}" 