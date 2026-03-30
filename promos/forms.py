from django import forms
from . import models
from services.models import Service
from products.models import Product


class PromoForm(forms.ModelForm):
    applicable_services = forms.ModelMultipleChoiceField(
        queryset=Service.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-control'}),
        label="Serviços Disponíveis"
    )

    applicable_products = forms.ModelMultipleChoiceField(
        queryset=Product.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-control'}),
        label="Produtos-Peças Disponíveis"
    )
 
    class Meta:
        model = models.PromoCampaign
        fields = '__all__'

        widgets = {
            'number': forms.TextInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'discount_type': forms.Select(attrs={'class': 'form-control'}),
            'discount_value': forms.NumberInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'active': forms.Select(attrs={'class': 'form-control'}),
            'partner_name': forms.TextInput(attrs={'class': 'form-control'}),
            'partner_cnpj': forms.TextInput(attrs={'class': 'form-control'}),
            'partner_category': forms.TextInput(attrs={'class': 'form-control'}),
            'elibilility': forms.TextInput(attrs={'class': 'form-control'}),
            'promo_code': forms.TextInput(attrs={'class': 'form-control'}),
            'usage_limit_per_customer': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_usage_limit': forms.NumberInput(attrs={'class': 'form-control'}),
            'banner': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'priority': forms.TextInput(attrs={'class': 'form-control'}),
        }

        labels = {
            'number': 'Número da Campanha',
            'name': 'Nome da Campanha',
            'description': 'Descrição',
            'discount_type': 'Tipo de Desconto',
            'discount_value': 'Valor do Desconto - R$',
            'start_date': 'Início da Campanha',
            'end_date': 'Fim da Campanha',
            'active': 'Status',
            'partner_name': 'Razão Social',
            'partner_cnpj': 'CNPJ',
            'partner_category': 'Categoria',
            'elibilility': 'Elegibilidade, p.ex.: Novos clientes - Ordens de serviço acima de R$ 500,00 - Se fizer alinhamento + balanceamento, ganha um desconto no rodízio',
            'promo_code': 'Código da Promoção',
            'usage_limit_per_customer': 'Limite de Uso na Campanha',
            'total_usage_limit': 'Tota de Limite',
            'banner': 'Imagem da Campanha',
            'priority': 'Prioridade',
        }
