from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime
from clients.models import Client
from brands.models import Brand


def validate_year(value):
    current_year = datetime.now().year
    if value < 1900 or value > current_year:
        raise ValidationError(f"O ano deve ser entre 1900 e {current_year}.")
 
class Car(models.Model):
    KIND_FUEL = [
        ('GASOLINA', 'Gasolina'),
        ('ETANOL', 'Etanol'),
        ('DIESEL', 'Diesel'),
        ('FLEX', 'Flex (Gasolina/Etanol)'),
        ('GNV', 'Gás Natural (GNV)'),
        ('ELETRICO', 'Elétrico'),
        ('HIBRIDO', 'Híbrido'),
    ]

    CATEGORY = [
        ('PASSEIO', 'Passeio'),
        ('UTILITARIO', 'Utilitário'),
        ('CARGA', 'CARGA'),]
    
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name='cars')
    plates = models.CharField(max_length=10, unique=True)
    renavan = models.CharField(max_length=100)
    chassi = models.CharField(max_length=100, blank=True, null=True)
    brand = models.ForeignKey(Brand,on_delete=models.PROTECT, related_name='cars')
    model = models.CharField(max_length=150)
    year_factory = models.IntegerField(
        validators=[validate_year],
        help_text="Informe o ano de fabricação com 4 dígitos."
    )
    year_model = models.IntegerField(
        validators=[validate_year],
        help_text="Informe o ano do Modelo com 4 dígitos."
    )
    color = models.CharField(max_length=50, blank=True, null=True)
    motor = models.CharField(max_length=20, blank=True, null=True)
    fuel = models.CharField(
        max_length=100, 
        choices=KIND_FUEL)
    category = models.CharField(
        max_length=100,
        choices=CATEGORY
    )
    km = models.IntegerField(default=0)
    comments = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['plates']

    def __str__(self):
        return self.plates
