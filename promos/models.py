from django.db import models
from django.utils import timezone
from products.models import Product
from partners.models import Partner
from services.models import Service


def generate_default_campaign_number():
    # Lógica para gerar um número único
    last_campaign = PromoCampaign.objects.order_by('-id').first()
    if last_campaign:
        return f"CAMP{last_campaign.id + 1:04d}"
    return "CAMP0001"

class PromoCampaign(models.Model):

    DISCOUNT_TYPE_CHOICES = [
        ('percent', 'Porcentagem'),
        ('fixed', 'Valor Fixo'),
        ('bundle', 'Pacote de Serviços'),
        ('gift', 'Brinde'),
        ('cashback', 'Cashback'),
    ]

    STATUS = [
        ('ATIVA', 'Ativa'),
        ('INATIVA', 'Inativa'),
        ('CANCELADA', 'Cancelada'),
    ]

    number = models.CharField(max_length=20)#, unique=True, default=generate_default_campaign_number)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    discount_type = models.CharField(max_length=20, choices=DISCOUNT_TYPE_CHOICES)
    discount_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    active = models.CharField(max_length=20, choices=STATUS)
    applicable_services = models.JSONField(blank=True, null=True)
    applicable_products = models.JSONField(blank=True, null=True)
    #participating_partners  = models.ManyToManyField(Partner, related_name='partners')
    partner_name = models.CharField(max_length=250, blank=True, null=True)
    partner_cnpj = models.CharField(max_length=18, blank=True, null=True)
    partner_category = models.CharField(max_length=100, blank=True, null=True)  # ← Adicione esse também
    elibilility = models.TextField(blank=True, null=True)
    promo_code = models.CharField(max_length=50, blank=True, null=True, unique=True)
    usage_limit_per_customer = models.PositiveIntegerField("Limite por Cliente", null=True, blank=True)
    total_usage_limit = models.PositiveIntegerField("Limite Total de Usos", null=True, blank=True)
    banner = models.ImageField(
        upload_to="promo_banners/", 
        blank=True, 
        null=True,
        verbose_name="Banner Promocional")
    priority = models.IntegerField("Prioridade de Exibição", default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        ordering = ["-priority", "-start_date"] 
        verbose_name = "Campanha Promocional"
        verbose_name_plural = "Campanhas Promocionais"

    def __str__(self):
        return self.name

    def is_active_now(self):
        now = timezone.now()
        return self.active and self.start_date <= now <= self.end_date

