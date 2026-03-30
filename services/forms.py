from django import forms
from . import models

class ServiceForm(forms.ModelForm):

    class Meta:
        model = models.Service
        fields = ['name', 'hourly_rate', 'hours', 'description', 'comments']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'hourly_rate': forms.NumberInput(attrs={'class': 'form-control'}),
            'hours': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_service': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows':5}),
            'comments': forms.Textarea(attrs={'class': 'form-control', 'rows':5}),

        }
        labels = {
            'name': 'Nome do Serviço',
            'hourly_rate': 'Valor Hora do Serviço (R$)',
            'hours': 'Quantidade de Horas para Executar o Serviço',
            'total_service': 'Valor total do Serviço',
            'description': 'Descrição',
            'comments': 'Observações',
        }  