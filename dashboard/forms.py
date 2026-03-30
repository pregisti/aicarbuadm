from django import forms
from . import models

class Dashboard_Form(forms.ModelForm):

    class Meta: 
        model = models.Dashboard
        fields = ['car', 'last_budget', 'last_alert', 'last_mileage', 'total_budgets', 'total_alerts', 'total_mileage', 'next_maintenance_date', 'next_mileage_alert']

        widgets = {
            'car': forms.Select(attrs={'class': 'form-control'}), #este dicionário será para controlar o visual com bootstrap, através dos atributos (attrs)
            'last_budget': forms.forms.NumberInput(attrs={'class': 'form-control'}),
            'last_alert': forms.TextInput(attrs={'class': 'form-control'}),
            'last_mileage': forms.TextInput(attrs={'class': 'form-control'}),
            'total_budgets': forms.TextInput(attrs={'class': 'form-control'}),
            'total_alerts': forms.TextInput(attrs={'class': 'form-control'}),
            'total_mileage': forms.TextInput(attrs={'class': 'form-control'}),
            'next_maintenance_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}) ,
            'next_mileage_alert': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'car': 'Placas',
            'last_budget': 'Última OS',
            'last_alert': 'Último Alerta',
            'last_mileage': 'Última KM',
            'total_budgets': 'Total de OS',
            'total_alerts': 'Total de Alertas',
            'total_mileage': 'KM Total Atual',
            'next_maintenance_date': 'DT Próx. Revisão',
            'next_mileage_alert': 'KM Próx. Revisão'
        }