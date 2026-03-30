from django import forms
from . import models

class BrandCategorieForm(forms.ModelForm):

    class Meta:
        model = models.BrandCategorie
        fields = ['name', 'description']
        #widgets é utilizado para que o bootstrap controle o visual, com todos os tipos de inputs (textinput, textarea, select, etc)
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}), #este dicionário será para controlar o visual com bootstrap, através dos atributos (attrs)
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows':5})
            
        }
        labels = {
            'name': 'Nome',
            'description': 'Descrição'
        } 