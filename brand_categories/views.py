from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics



class BrandCategorieListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.BrandCategorie
    template_name = 'bdcategorie_list.html'
    context_object_name = 'brand_categories'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'brand_categories.view_brand_categorie' #em todas as classes das views, precisa configurar o tipo de permissão que o usuário necessita, e a permissão deve ser configurada
                                              # lá no admin. então serão brands.view, brands.add, brands.delete, e assim por diante

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name') #captura por name que vir na requisição

        if name:
            queryset = queryset.filter(name__icontains=name) #ignora case sensitive, semelhante a like no sql

        return queryset
    
class BrandCategorieCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.BrandCategorie
    template_name = 'bdcategorie_create.html'
    form_class = forms.BrandCategorieForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('bdcategorie_list') #após registrar/gravar, redireciona para a url de name=brand_list
    permission_required = 'brand_categories.add_brand_categorie'

class BrandCategorieDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.BrandCategorie
    template_name = 'bdcategorie_detail.html'
    permission_required = 'brand_categories.view_brand_categorie'

class BrandCategorieUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.BrandCategorie
    template_name = 'bdcategorie_update.html'
    form_class = forms.BrandCategorieForm
    success_url = reverse_lazy('bdcategorie_list')
    permission_required = 'brand_categories.change_brand_categorie'

class BrandCategorieDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.BrandCategorie
    template_name = 'bdcategorie_delete.html'
    success_url = reverse_lazy('bdcategorie_list')
    permission_required = 'brand_categories.delete_brand_categorie'
    

class BrandCategorieCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.BrandCategorie.objects.all()
    serializer_class = serializers.BrandSerializer

class BrandCategorieRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.BrandCategorie.objects.all()
    serializer_class = serializers.BrandSerializer #só criamos o serializer quando vamos usar as vies api para acesso via rest, 
                                                   #se for somente full-stack não precisa de serializer