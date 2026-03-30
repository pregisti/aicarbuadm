from django import forms
from . import models

class Payment_MethodForm(forms.ModelForm):

    class Meta:
        model = models.PayMent_Method
        fields = ['name', 'description']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }

        labels = {
            'name': 'Método de Pagamento (Crédito, Débito, Pix, etc.)',
            'description': 'Descrição',
        }