from django import forms
from . import models

class CarForm(forms.ModelForm):

    class Meta:
        model = models.Car
        fields = ['client', 'plates', 'renavan', 'chassi', 'brand', 'model', 'year_factory', 'year_model', 'color', 'motor', 'fuel', 'category', 'km', 'comments']
        #widgets é utilizado para que o bootstrap controle o visual, com todos os tipos de inputs (textinput, textarea, select, etc)
        widgets = {
            'client': forms.Select(attrs={'class': 'form-control'}), #este dicionário será para controlar o visual com bootstrap, através dos atributos (attrs)
            'plates': forms.TextInput(attrs={'class':'form-control'}),
            'renavan':forms.TextInput(attrs={'class': 'form-control'}),
            'chassi': forms.TextInput(attrs={'class': 'form-control'}),
            'brand': forms.Select(attrs={'class': 'form-control'}),
            'model': forms.TextInput(attrs={'class': 'form-control'}),
            'year_factory': forms.TextInput(attrs={'class': 'form-control'}),
            'year_model': forms.TextInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'motor': forms.TextInput(attrs={'class': 'form-control'}),
            'fuel': forms.Select(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'km': forms.TextInput(attrs={'class': 'form-control'}),
            'comments': forms.Textarea(attrs={'class': 'form-control', 'rows':5})
            
        }
        labels = {
            'client': 'Nome do Cliente',
            'plates': 'Placas',
            'renavan': 'Renavan',
            'chassi': 'Chassi',
            'brand': 'Marca do Veículo (Ford, Honda, GM, etc.)',
            'model': 'Modelo do Veículo',
            'year_factory': 'Ano de Fabricação',
            'year_model': 'Ano do Modelo',
            'color': 'Cor',
            'motor': 'Motorização',
            'fuel': 'Combustível',
            'category': 'Categoria',
            'km': 'Quilometragem',
            'comments': 'Descrição'
        }