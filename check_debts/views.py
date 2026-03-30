import requests  # Biblioteca para fazer chamadas HTTP externas
from django.views.generic import FormView  # Classe genérica baseada em formulários
from django.conf import settings  # Para acessar configurações do projeto
from django.shortcuts import render  # Função para renderizar templates HTML
from django.contrib import messages  # Para exibir mensagens ao usuário
from django.http import HttpResponseServerError  # Para retornar erro 500 se algo der errado

from .forms import TaxCheckForm  # Importa o formulário de consulta de débitos
from utils.jwt_auth import get_jwt_access_token  # Função utilitária que obtém o token JWT autenticado

# View baseada em classe para exibir formulário e consultar API de débitos
class TaxCheckView(FormView):
    template_name = 'check_debts.html'  # Template inicial com o formulário
    form_class = TaxCheckForm  # Classe de formulário usada na view

    # Chamado quando o formulário é enviado e válido
    def form_valid(self, form):
        plates = form.cleaned_data.get("plates")    # Obtém valor do campo 'plates'
        renavam = form.cleaned_data.get("renavam")  # Obtém valor do campo 'renavam'

        # Tenta obter o token JWT para autenticação na API Carbu
        try:
            access_token = get_jwt_access_token()  # Chamada à função que retorna token JWT
        except Exception as e:
            # Se falhar, mostra erro na tela e exibe formulário novamente
            messages.error(self.request, f"Erro ao autenticar com a API Carbu: {str(e)}")
            return self.render_to_response(self.get_context_data(form=form))

        # Cabeçalhos HTTP com o token JWT
        headers = {
            "Authorization": f"Bearer {access_token}",  # Cabeçalho de autenticação
            "Content-Type": "application/json"          # Tipo de conteúdo esperado
        }

        # Recupera a URL da API Carbu a partir do settings
        url = getattr(settings, 'CARBU_API_URL', None)
        if not url:
            # Se não configurada, retorna erro 500
            return HttpResponseServerError("Configuração da URL da API Carbu ausente.")

        # Monta os parâmetros da consulta à API
        params = {}
        if plates:
            params['plates'] = plates.strip()  # Remove espaços em branco
        if renavam:
            params['renavam'] = renavam.strip()

        try:
            # Faz a requisição GET para a API Carbu
            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()  # Lança exceção se status HTTP não for 2xx

            #print("Passei por aqui")  # Debug: confirma que a resposta foi bem-sucedida

            data = response.json()  # Converte a resposta JSON em dicionário Python

            # Renderiza o template de resultados, passando os dados recebidos
            return render(self.request, 'taxes_result.html', {
                'form': form,        # Mantém o formulário na tela
                'results': data      # Dados retornados da API
            })
        
        except requests.exceptions.HTTPError as e:
            # Erro de resposta HTTP (ex: 401, 403, 500)
            return self.render_to_response(self.get_context_data(
                form=form,
                error=f"Erro HTTP na consulta: {response.status_code} - {response.text}"
            ))
        except requests.exceptions.RequestException as e:
            # Erro geral de requisição (timeout, conexão recusada etc.)
            return self.render_to_response(self.get_context_data(
                form=form,
                error=f"Erro ao consultar débitos: {str(e)}"
            ))

    # Chamado automaticamente quando o formulário enviado é inválido
    def form_invalid(self, form):
        print("[DEBUG] Formulário inválido")  # Mensagem no terminal
        print(form.errors)                    # Mostra erros de validação
        messages.error(self.request, "Erro no preenchimento do formulário.")  # Mensagem para o usuário
        return self.render_to_response(self.get_context_data(form=form))  # Reexibe formulário com erros
