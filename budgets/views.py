import json
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .serializers import BudgetSerializer
from django_filters.rest_framework import DjangoFilterBackend
from decimal import Decimal
#from app import metrics


class BudgetListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.Budget
    template_name = 'budget_list.html'
    context_object_name = 'budgets'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'budgets.view_budget'

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        number_os = self.request.GET.get('number_os') #captura por name que vir na requisição

        if number_os:
            queryset = queryset.filter(number_os__icontains=number_os) #ignora case sensitive, semelhante a like no sql

        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        #context['os_metrics'] = metrics.get_os_metrics()

        return context
    
class BudgetCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Budget
    template_name = 'budget_create.html'
    form_class = forms.BudgetForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('budget_list') #após registrar/gravar, redireciona para a url de name=budget_list
    permission_required = 'budgets.add_budget'

class BudgetDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Budget
    template_name = 'budget_detail.html'
    permission_required = 'budgets.view_budget'

class BudgetUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Budget
    template_name = 'budget_update.html'
    form_class = forms.BudgetForm
    success_url = reverse_lazy('budget_list')
    permission_required = 'budgets.change_budget'

class BudgetDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.Budget
    template_name = 'budget_delete.html'
    success_url = reverse_lazy('budget_list')
    permission_required = 'budgets.delete_budget'
    

class BudgetCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Budget.objects.all() 
    serializer_class = serializers.BudgetSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        plates = self.request.query_params.get("plates")  # parâmetro ?car=XXX-1234
        print('Placa recebida: ', plates)

        if plates:
            queryset = queryset.filter(plates__icontains=plates)  # car é string no JSONField
            print('Queryset: ', queryset)
        return queryset 


class BudgetRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = serializers.BudgetSerializer
    queryset = models.Budget.objects.all()
    lookup_field = "number_os" #permite buscar por number_os
    

class OSCreateAPIView(generics.CreateAPIView):
    queryset = models.Budget.objects.all()
    serializer_class = BudgetSerializer

    def create(self, request, *args, **kwargs):
        print("\n🔍 RECEBENDO PAYLOAD:")
        print(json.dumps(request.data, indent=4, ensure_ascii=False))

        try:
            data = request.data

            # Convertendo valores numéricos corretamente
            total_services = Decimal(str(data.get("total_services", "0")))
            total_products = Decimal(str(data.get("total_products", "0")))
            total_os = Decimal(str(data.get("total_os", "0")))

            # Criando o orçamento no banco de dados
            budget = models.Budget.objects.create(
                number_os=data["number_os"],
                partner_name=data["partner_name"],
                partner_cnpj=data["partner_cnpj"],
                partner_category=data["partner_category"],
                status=data["status"],
                total_services=total_services,
                total_products=total_products,
                total_os=total_os,
                comments=data.get("comments", ""),
                plates=data.get("plates"),              # string simples
                client=data.get("client", {}),          # JSONField
                products=data.get("products", []),      # JSONField
                services=data.get("services", []),      # JSONField
                next_maintenance_date=data.get("next_maintenance_date", None),
            )

            serializer = BudgetSerializer(budget)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)