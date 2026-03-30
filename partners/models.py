from django.db import models
import re
from django.core.exceptions import ValidationError
from categories.models import Category


def validar_cep(value):
    if not re.match(r'^\d{5}-?\d{3}$', value):
        raise ValidationError("O CEP deve estar no formato 00000-000 ou 00000000.")
    

def validar_cnpj(value):
    """Valida o formato e os dígitos do CNPJ"""
    cnpj = re.sub(r'\D', '', value)  # Remove caracteres não numéricos
    
    if len(cnpj) != 14 or not cnpj.isdigit():
        raise ValidationError("CNPJ inválido. O formato deve ser XX.XXX.XXX/XXXX-XX")

    # Validação matemática do CNPJ (algoritmo oficial)
    def calcular_dv(cnpj_parcial):
        pesos = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        soma = sum(int(cnpj_parcial[i]) * pesos[i + 1] for i in range(12))
        dv1 = 11 - (soma % 11)
        dv1 = dv1 if dv1 < 10 else 0

        soma = sum(int(cnpj_parcial[i]) * pesos[i] for i in range(13))
        dv2 = 11 - (soma % 11)
        dv2 = dv2 if dv2 < 10 else 0

        return dv1, dv2

    if calcular_dv(cnpj[:12]) != (int(cnpj[12]), int(cnpj[13])):
        raise ValidationError("CNPJ inválido. Os dígitos verificadores não conferem.")

    return value

# Create your models here.
class Partner(models.Model):

    KYND = [
        ('MEI', 'MEI'),
        ('EIRELI', 'EIRELI'),
        ('LTDA', 'LTDA'),
        ('SA', 'SA'),
    ]

    SITUACAO = [
        ('ATV', 'Ativo'),
        ('PROSP', 'Prospecção'),
        ('INAT', 'Inativo'),

    ]

    name = models.CharField(max_length=255)
    fantasy_name = models.CharField(max_length=255, blank=True, null=True)
    cnpj = models.CharField(max_length=18, unique=True)
    cnae = models.CharField(max_length=10, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.DO_NOTHING, related_name='partners')  
    type = models.CharField(
        max_length=20,
        choices=KYND, 
        default='MEI' 
    )
    
    street = models.CharField(max_length=255, blank=True, null=True)
    number = models.IntegerField(blank=True, null=True)
    district = models.CharField(max_length=100, blank=True, null=True)    
    city = models.CharField(max_length=150, blank=True, null=True)
    state = models.CharField(max_length=150, blank=True, null=True)
    zip_code = models.CharField(max_length=9, validators=[validar_cep])
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    e_mail = models.EmailField(unique=True)
    site = models.CharField(max_length=150, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=50,
        choices= SITUACAO,
        default='Prospecção'
    )
    contact = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name