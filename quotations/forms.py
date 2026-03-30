from django import forms
from . import models

"""
class QuoteRequestForm(forms.ModelForm):
    vehicle_type = forms.CharField(label='Tipo do veículo', max_length=50)
    brand = forms.CharField(label='Marca do veículo', max_length=80)
    model = forms.CharField(label='Modelo do veículo', max_length=100)
    year = forms.CharField(label='Ano do veículo', max_length=4)
    market_value = forms.DecimalField(label='Valor do veículo', max_digits=10, decimal_places=2)
    is_armored = forms.BooleanField(label='É blindado?', required=False)
    is_adapted = forms.BooleanField(label='É adaptado PCD?', required=False)

    #Owner
    age = forms.IntegerField(label='Idade do proprietário')
    gender = forms.ChoiceField(choices=[('M', 'Masculino'), ('F', 'Feminino')])
    marital_status = forms.ChoiceField(label='Estado Cívil', choices=[('C', 'Casado'), ('S', 'Solteiro'), ('O', 'Outro')])
    zipcode = forms.CharField(label='CEP', max_length=9)

    #usage
    type = forms.ChoiceField(label='Tipo de uso', choices=[('C', 'Casado'), ('S', 'Solteiro'), ('O', 'Outro')])
    estimated_km_per_year = forms.IntegerField(label='KM estimado por ano')
    garage_type = forms.ChoiceField(label='Tipo de garagem',choices=[('C', 'Casado'), ('S', 'Solteiro'), ('O', 'Outro')])

    #coberturas
    coverages = forms.CharField(label='Ano do veículo', max_length=4)
    deductible_value = forms.CharField(label='Ano do veículo', max_length=4)
    assistances = forms.CharField(label='Ano do veículo', max_length=4)

    #histórico
    bonus_class = forms.CharField(label='Classe de bonus', max_length=4)
    previous_claims = forms.BooleanField(label='Já teve Sinistro?', required=False)

"""
# Formulário para listar ou filtrar cotações existentes
class InsuranceQuoteSearchForm(forms.ModelForm):
    class Meta:
        model = models.InsuranceQuote
        fields = ['proposal_number', 'status', 'quote_value', 'insurer', 'response_data']#, 'created_at']

        widgets = {
            'proposal_number': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.TextInput(attrs={'class': 'form-control'}),
            'quote_value': forms.TextInput(attrs={'class': 'form-control'}),
            'insurer': forms.TextInput(attrs={'class': 'form-control'}),
            'response_data': forms.Textarea(attrs={'class': 'form-control'}),
            #'created_at': forms.TimeField(attrs={'class': 'form-control'}),
        }
        
        labels = {
            'proposal_number': 'Número da Proposta',
            'status': 'Status da Proposta',
            'quote_value': 'Valor da Proposta - R$', 
            'insurer': 'Seguradora', 
            'response_data': 'Coberturas', 
            #'created_at': 'Data da Proposta'
        }        