from django.db import models


class InsuranceQuote(models.Model):
    proposal_number = models.CharField(max_length=50)
    plates = models.CharField(max_length=8, blank=True, null=True)
    name = models.CharField(max_length=250, blank=True, null=True)
    cpf = models.CharField(max_length=12, blank=True, null=True)
    status = models.CharField(max_length=20)
    quote_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    insurer = models.CharField(max_length=100)  # ✅ novo campo
    response_data = models.JSONField(blank=True, null=True)  # ✅ novo campo

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.proposal_number} - {self.status}"

 
''''

class InsuranceQuote(models.Model):
     
    # Dados do veículo
    vehicle_type = models.CharField(max_length=20)
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.IntegerField()
    market_value = models.DecimalField(max_digits=10, decimal_places=2)
    is_armored = models.BooleanField(default=False)
    is_adapted = models.BooleanField(default=False)

    # Dados do proprietário
    owner_age = models.IntegerField()
    owner_gender = models.CharField(max_length=10)
    owner_marital_status = models.CharField(max_length=20)
    owner_cep = models.CharField(max_length=10)

    # Perfil de uso
    usage_type = models.CharField(max_length=20)
    estimated_km_per_year = models.IntegerField()
    garage_type = models.CharField(max_length=20)

    # Cobertura
    coverages = models.JSONField()
    deductible_value = models.DecimalField(max_digits=10, decimal_places=2)
    assistances = models.JSONField()

    # Histórico
    bonus_class = models.IntegerField()
    previous_claims = models.IntegerField()

    #Reposta da Seguradora Valor da cotação
    proposal_number = models.CharField(max_length=20, unique=True, editable=False)
    status = models.CharField(max_length=20, default='pending')
    quote_value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    response_details = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return f"{self.proposal_number} - {self.status}"

'''