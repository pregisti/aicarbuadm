from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics



class CarListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.Car
    template_name = 'car_list.html'
    context_object_name = 'cars'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'cars.view_car'

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        plate = self.request.GET.get('plates') #captura por name que vir na requisição

        if plate:
            queryset = queryset.filter(plate__icontains=plate) #ignora case sensitive, semelhante a like no sql

        return queryset
    
class CarCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Car
    template_name = 'car_create.html'
    form_class = forms.CarForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('car_list') #após registrar/gravar, redireciona para a url de name=brand_list
    permission_required = 'cars.add_car'

class CarDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Car
    template_name = 'car_detail.html'
    permission_required = 'cars.view_car'

class CarUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Car
    template_name = 'car_update.html'
    form_class = forms.CarForm
    success_url = reverse_lazy('car_list')
    permission_required = 'cars.change_car'

class CarDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.Car
    template_name = 'car_delete.html'
    success_url = reverse_lazy('car_list')
    permission_required = 'cars.delete_car'
    

class CarCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Car.objects.all()
    serializer_class = serializers.CarSerializer

class CarRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Car.objects.all()
    serializer_class = serializers.CarSerializer