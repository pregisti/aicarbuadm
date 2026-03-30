from django import forms
from . import models


class PartnerForm(forms.ModelForm):
    class Meta:
        model = models.Partner
        fields = ['name', 'fantasy_name', 'cnpj', 'cnae', 'category','type', 'street', 'number', 'district', 'city', 'state', 'zip_code', 'latitude', 'longitude', 'phone', 'e_mail', 'site', 'description', 'status', 'contact']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'fantasy_name': forms.TextInput(attrs={'class': 'form-control'}), 
            'cnpj': forms.TextInput(attrs={'class': 'form-control'}), 
            'cnae': forms.TextInput(attrs={'class': 'form-control'}), 
            'category': forms.Select(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-control'}), 
            'street': forms.TextInput(attrs={'class': 'form-control'}),
            'number': forms.TextInput(attrs={'class': 'form-control'}), 
            'district': forms.TextInput(attrs={'class': 'form-control'}), 
            'city': forms.TextInput(attrs={'class': 'form-control'}), 
            'state': forms.TextInput(attrs={'class': 'form-control'}), 
            'zip_code': forms.TextInput(attrs={'class': 'form-control'}), 
            'latitude': forms.NumberInput(attrs={'step': 'any', 'placeholder': 'Ex: -23.550520'}),
            'longitude': forms.NumberInput(attrs={'step': 'any', 'placeholder': 'Ex: -46.633308'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}), 
            'e_mail': forms.TextInput(attrs={'class': 'form-control'}), 
            'site': forms.TextInput(attrs={'class': 'form-control'}), 
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows':5}),  
            'status': forms.Select(attrs={'class': 'form-control'}), 
            'contact': forms.TextInput(attrs={'class': 'form-control'}) ,
        }

        labels = {
            'name': 'Razão Social',
            'fantasy_name': 'Nome Fantasia', 
            'cnpj': 'CNPJ', 
            'cnae': 'CNAE', 
            'category': 'Categoria',
            'type': 'Tipo Jurídico', 
            'street': 'Rua, Av. Estr. Rod. etc.', 
            'number': 'Nº',
            'district': 'Bairro', 
            'city': 'Cidade', 
            'state': 'UF - Estado', 
            'zip_code': 'CEP', 
            'latitude': 'Latitude',
            'Longitude': 'Longitude',
            'phone': 'Telefone Principal', 
            'e_mail': 'E-mail de Contato', 
            'site': 'URL do Site', 
            'description': 'Descrição', 
            'status': 'Status (Ativo, Inativo, Prospecção, etc)', 
            'contact': 'Nome do Contato Principal' ,
        }