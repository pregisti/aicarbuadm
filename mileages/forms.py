from django import forms
from . import models

class MileagesForm(forms.ModelForm):

    class Meta:
        model = models.MileageHistory
        fields = ['car', 'mileage', 'date', 'source']

        widgets = {
            'car': forms.Select(attrs={'class': 'form-control'}), 
            'mileage': forms.NumberInput(attrs={'class':'form-control'}), 
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}), 
            'source': forms.Select(attrs={'class': 'form-control'}), 
        }
        labels = {
            'car': 'Placas', 
            'mileage': 'Km atual', 
            'date': 'Data de atualização', 
            'source': 'Tipo de Usuário'
        }