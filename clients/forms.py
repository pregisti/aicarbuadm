from django import forms
from . import models

class ClientForm(forms.ModelForm):

    class Meta: 
        model = models.Client
        fields = ['name', 'sex', 'cpf_cnpj', 'celphone', 'phone', 'email', 'street', 'number', 'district', 'city', 'state', 'zipcode', 'latitude', 'longitude', 'comments']
        #widgets é utilizado para que o bootstrap controle o visual, com todos os tipos de inputs (textinput, textarea, select, etc)
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}), #este dicionário será para controlar o visual com bootstrap, através dos atributos (attrs)
            'sex': forms.Select(attrs={'class':'form-control'}),
            'cpf_cnpj':forms.TextInput(attrs={'class': 'form-control'}),
            'celphone': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.Select(attrs={'class': 'form-control'}),
            'email': forms.TextInput(attrs={'class': 'form-control'}),
            'street': forms.TextInput(attrs={'class': 'form-control'}),
            'number': forms.TextInput(attrs={'class': 'form-control'}),
            'district': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'zipcode': forms.TextInput(attrs={'class': 'form-control'}),
            'latitude': forms.NumberInput(attrs={'step': 'any', 'placeholder': 'Ex: -23.550520'}),
            'longitude': forms.NumberInput(attrs={'step': 'any', 'placeholder': 'Ex: -46.633308'}),
            'comments': forms.Textarea(attrs={'class': 'form-control', 'rows':5}),
            'partner_cnpj': forms.TextInput(attrs={'class': 'form-control'}),
            
        }
        labels = {
            'name': 'Nome do Cliente',
            'sex': 'Sexo',
            'cpf_cnpj': 'CPF ou CNPJ',
            'celphone': 'Telefone Móvel',
            'phone': 'Telefone Fixo',
            'email': 'E-mail',
            'street': 'Rua, Av. Rod., etc.',
            'number': 'Número',
            'district': 'Bairro',
            'city': 'Cidade',
            'state': 'Estado',
            'zipcode': 'CEP',
            'latitude': 'Latitude',
            'Longitude': 'Longitude',
            'comments': 'Observação',
            'partner_cnpj': 'CNPJ do Parceiro Associado ao cliente'
        }