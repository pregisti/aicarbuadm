from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class Client(models.Model):
    SEXO = [
        ('MASCULINO', 'Masculino'),
        ('FEMININO', 'Feminino')
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=300)
    sex = models.CharField(max_length=100, choices=SEXO, blank=True, null=True)
    cpf_cnpj = models.CharField(max_length=50)
    celphone = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(max_length=200, blank=True, null=True)
    street = models.CharField(max_length=300, blank=True, null=True)
    number = models.IntegerField(default=0)
    district = models.CharField(max_length=150, blank=True, null=True)
    city = models.CharField(max_length=200, blank=True, null=True)
    state = models.CharField(max_length=2, blank=True, null=True)
    zipcode = models.CharField(max_length=50, blank=True, null=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    comments = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    partner_cnpj = models.CharField(max_length=18, null=True, blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self): 
        return self.name