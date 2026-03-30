from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics



class ServiceListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.Service
    template_name = 'service_list.html'
    context_object_name = 'services'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'services.view_Service'

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name') #captura por name que vir na requisição

        if name:
            queryset = queryset.filter(name__icontains=name) #ignora case sensitive, semelhante a like no sql

        return queryset
    
class ServiceCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Service
    template_name = 'service_create.html'
    form_class = forms.ServiceForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('service_list') #após registrar/gravar, redireciona para a url de name=Service_list
    permission_required = 'services.add_service'

class ServiceDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Service
    template_name = 'service_detail.html'
    permission_required = 'services.view_service'

class ServiceUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Service
    template_name = 'service_update.html'
    form_class = forms.ServiceForm
    success_url = reverse_lazy('service_list')
    permission_required = 'services.change_service'

class ServiceDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.Service
    template_name = 'service_delete.html'
    success_url = reverse_lazy('service_list')
    permission_required = 'services.delete_service'
    

class ServiceCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Service.objects.all()
    serializer_class = serializers.ServiceSerializer

class ServiceRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Service.objects.all()
    serializer_class = serializers.ServiceSerializer