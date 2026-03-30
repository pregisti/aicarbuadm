from django import forms
import re  # Módulo de expressões regulares para validação da placa

class TaxCheckForm(forms.Form):
    # Campo para digitar a placa do veículo
    plates = forms.CharField(
        label="Placa",                  # Nome do campo exibido no HTML
        max_length=8,                   # Placas brasileiras têm no máximo 7 ou 8 caracteres
        required=False,                 # O campo não é obrigatório (validaremos depois se ao menos um campo foi preenchido)
        widget=forms.TextInput(attrs={'class': 'form-control'})  # Classe do Bootstrap para estilização
    )

    # Campo para digitar o RENAVAM
    renavam = forms.CharField(
        label="RENAVAM",                # Nome do campo exibido no HTML
        max_length=20,                  # RENAVAM pode ter até 11 dígitos, permitimos até 20 para segurança
        required=False,                 # Também não obrigatório isoladamente
        widget=forms.TextInput(attrs={'class': 'form-control'})  # Classe Bootstrap
    )

    # Validação específica do campo 'plates'
    def clean_plates(self):
        # Remove espaços e força letras maiúsculas
        plates = self.cleaned_data.get("plates", "").strip().upper()

        if plates:
            # Expressão regular que aceita:
            # - Formato antigo: ABC1234
            # - Formato novo Mercosul: ABC1D23
            pattern = r'^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$'
            if not re.match(pattern, plates):
                raise forms.ValidationError("Placa inválida. Use o formato AAA1234 ou AAA1A23.")
        
        # Retorna a placa validada
        return plates

    # Validação específica do campo 'renavam'
    def clean_renavam(self):
        # Remove espaços
        renavam = self.cleaned_data.get("renavam", "").strip()

        if renavam:
            # Verifica se são apenas números
            if not renavam.isdigit():
                raise forms.ValidationError("O RENAVAM deve conter apenas números.")

            # Verifica tamanho do RENAVAM (normalmente de 9 a 11 dígitos)
            if not 9 <= len(renavam) <= 11:
                raise forms.ValidationError("O RENAVAM deve ter entre 9 e 11 dígitos.")
        
        # Retorna o RENAVAM validado
        return renavam

    # Validação geral do formulário (executada após as individuais)
    def clean(self):
        # Executa as validações padrão do Django e das funções 'clean_<campo>'
        cleaned_data = super().clean()

        # Obtém os valores já validados individualmente
        plates = cleaned_data.get("plates")
        renavam = cleaned_data.get("renavam")

        # Verifica se pelo menos um dos dois campos foi preenchido
        if not plates and not renavam:
            raise forms.ValidationError("Informe ao menos a Placa ou o RENAVAM para realizar a consulta.")

        # Retorna o dicionário com os dados limpos e validados
        return cleaned_data
