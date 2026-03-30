from django import forms
from . import models

class BudgetForm(forms.ModelForm):

    class Meta:
        model = models.Budget
        #fields = ['partner_name', 'partner_cnpj', 'partner_category', 'number_os', 'status', 'total_services', 'total_products', 'total_os', 'comments']
        fields = ['number_os', 'partner_name', 'partner_cnpj', 'partner_category', 'status', 'total_services', 'total_products', 'total_os', 'plates', 'client', 'comments']#, 'products', 'services']
        
        widgets = {
            'number_os': forms.TextInput(attrs={'class': 'form-control'}),
            'partner_name': forms.TextInput(attrs={'class': 'form-control'}),
            'partner_cnpj': forms.TextInput(attrs={'class': 'form-control'}),
            'partner_category': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}), 
            'total_services': forms.NumberInput(attrs={'class': 'form-control'}), 
            'total_products': forms.NumberInput(attrs={'class': 'form-control'}), 
            'total_os': forms.NumberInput(attrs={'class': 'form-control'}), 
            'plates': forms.TextInput(attrs={'class': 'form-control'}),
            'client': forms.TextInput(attrs={'class': 'form-control'}),
            
            'comments': forms.Textarea(attrs={'class': 'form-control', 'rows':5}),

            
        }
        labels = {
            'number_os': 'Número da Os',
            'partner_name': 'Parceiro', 
            'partner_cnpj': 'CNPJ',  
            'partner_category': 'Categorya',
            'status': 'Status da OS',  
            'total_services': 'Valor Total dos Serviços (R$)', 
            'total_products': 'Valor Total da Peças (R$)',  
            'total_os': 'Valor Total da OS', 
            'plates': 'Placas',
            'client': 'Cliente',
            'comments': 'Observações', 
            
        }