from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
#from app import metrics
from . import models, forms, serializers
from categories.models import Category
from brands.models import Brand
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics


class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.Product
    template_name = 'product_list.html'
    context_object_name = 'products' #conjunto de dados que é enviado pela view ao template
    paginate_by = 10
    permission_required = 'products.view_product'

    def get_queryset(self):
        queryset = super().get_queryset()
        title = self.request.GET.get('title')
        serial_number = self.request.GET.get('serial_number')
        category = self.request.GET.get('category')  #nestas linhas nós estamos capturando a category e brand
        brand = self.request.GET.get('brand')

        #a sequência abaixo, é usada para filtrar o iten selecionado no HTML, para os filtros incluídos
        if title:
            queryset = queryset.filter(title__icontains=title) #ignora case sensitive, semelhante a like no sql
        
        if category:
            queryset = queryset.filter(category__id=category)

        if brand: 
            queryset = queryset.filter(brand__id=brand)
        
        if serial_number:
            queryset = queryset.filter(serial_number__icontains=serial_number) #o icontains traz tudo que tiver parte do que foi digitado

        return queryset
    
    def get_context_data(self, **kwargs): #aqui, estamos sobrescrevendo o método get_context_data, para poder buscar e acrescentar dados de metrics, categories e brands
        context = super().get_context_data(**kwargs)
        #context ['product_metrics'] = metrics.get_product_metrics()
        context ['categories'] = Category.objects.all()
        context ['brands'] = Brand.objects.all() 

        return context

class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Product
    template_name = 'product_create.html'
    form_class = forms.ProductForm
    success_url = reverse_lazy('product_list')
    permission_required = 'products.add_product'

class ProductDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Product
    template_name = 'product_detail.html'
    permission_required = 'products.view_product'

class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Product
    template_name = 'product_update.html'
    form_class = forms.ProductForm
    success_url = reverse_lazy('product_list')
    permission_required = 'products.change_product'

class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = models.Product
    template_name = 'product_delete.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'products.delete_product'

class ProductCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Product.objects.all()
    serializer_class = serializers.ProductSerializer

class ProductRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Product.objects.all()
    serializer_class = serializers.ProductSerializer    