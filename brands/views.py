from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics



class BrandListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.Brand
    template_name = 'brand_list.html'
    context_object_name = 'brands'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'brands.view_brand' #em todas as classes das views, precisa configurar o tipo de permissão que o usuário necessita, e a permissão deve ser configurada
                                              # lá no admin. então serão brands.view, brands.add, brands.delete, e assim por diante

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name') #captura por name que vir na requisição

        if name:
            queryset = queryset.filter(name__icontains=name) #ignora case sensitive, semelhante a like no sql

        return queryset
    
class BrandCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Brand
    template_name = 'brand_create.html'
    form_class = forms.BrandForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('brand_list') #após registrar/gravar, redireciona para a url de name=brand_list
    permission_required = 'brands.add_brand'

class BrandDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Brand
    template_name = 'brand_detail.html'
    BrandDetailView = 'brands.view_brand'

class BrandUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Brand
    template_name = 'brand_update.html' 
    form_class = forms.BrandForm
    success_url = reverse_lazy('brand_list')
    permission_required = 'brands.change_brand'

class BrandDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.Brand
    template_name = 'brand_delete.html'
    success_url = reverse_lazy('brand_list')
    permission_required = 'brands.delete_brand'
    

class BrandCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Brand.objects.all()
    serializer_class = serializers.BrandSerializer

class BrandRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Brand.objects.all()
    serializer_class = serializers.BrandSerializer #só criamos o serializer quando vamos usar as vies api para acesso via rest, 
                                                   #se for somente full-stack não precisa de serializer