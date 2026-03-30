from django import forms
from . import models

class AlertForm(forms.ModelForm):

    class Meta:
        model = models.CarAlert
        fields = ['car', 'alert_type', 'severity', 'message', 'due_date', 'status']

        widgets = {
            'car': forms.Select(attrs={'class': 'form-control'}),
            'alert_type': forms.Select(attrs={'class':'form-control'}),
            'severity': forms.Select(attrs={'class':'form-control'}), 
            'message': forms.TextInput(attrs={'class':'form-control'}), 
            'due_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class':'form-control'}),
        }
        labels = {
            'car': 'Placas',
            'alert_type': 'Tipo de alerta',
            'severity': 'Severidade', 
            'message': 'Mensagem', 
            'due_date': 'Data de Vencimento', 
            'status': 'Status'
        } 