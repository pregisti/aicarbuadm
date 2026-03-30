from typing import Any
from django.db.models.query import QuerySet
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms
from . import serializers
from .serializers import ClientRegisterSerializer, EmailLoginSerializer
from .models import Client
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics
from django.contrib.auth.models import User
from localizations.utils import get_lat_lon_by_cep
from django.shortcuts import get_object_or_404, render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
import secrets
import string
from rest_framework_simplejwt.views import TokenObtainPairView



class EmailLoginView(APIView):
    def post(self, request):
        serializer = EmailLoginSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)

class ClientListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.Client
    template_name = 'client_list.html'
    context_object_name = 'clients'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'clients.view_client'

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('names') #captura por name que vir na requisição

        if name:
            queryset = queryset.filter(name__icontains=name) #ignora case sensitive, semelhante a like no sql

        return queryset
    
class ClientCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Client
    template_name = 'client_create.html'
    form_class = forms.ClientForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('client_list') #após registrar/gravar, redireciona para a url de name=brand_list
    permission_required = 'clients.add_client'

    def form_valid(self, form):
        client = form.save(commit=False)

        #obter localização
        lat, lon = get_lat_lon_by_cep(client.zipcode)
        if lat and lon:
            # Garante que vai salvar como float com ponto
            client.latitude = float(str(lat).replace(',', '.'))
            client.longitude = float(str(lon).replace(',', '.'))

         # Verifica se já existe um User com este e-mail
        if client.email and not User.objects.filter(email=client.email).exists():
            # Gera senha aleatória
            generated_password = ''.join(secrets.choice(string.ascii_letters + string.digits + "!@#$%&*") for _ in range(12))

            # Cria usuário
            user = User.objects.create_user(
                username=client.email,
                email=client.email,
                password=generated_password
            )
            client.user = user  # Associa o user ao client

            # (Opcional) Você pode logar isso ou enviar por e-mail depois
            print(f"Senha gerada para {client.email}: {generated_password}")
        
        client.save()
        return super().form_valid(form)


class ClientDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Client
    template_name = 'client_detail.html'
    permission_required = 'clients.view_client'

class ClientUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Client
    template_name = 'client_update.html'
    form_class = forms.ClientForm
    success_url = reverse_lazy('client_list')
    permission_required = 'clients.change_client'

class ClientDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.Client
    template_name = 'client_delete.html'
    success_url = reverse_lazy('client_list')
    permission_required = 'clients.delete_client'
    
class ClientCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.Client.objects.all()
    serializer_class = serializers.ClientSerializer

class ClientRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Client.objects.all()
    serializer_class = serializers.ClientSerializer

# este APIView deverá ser utilizado para que o próprio cliente faça seu 
# cadastro com senha
class ClientRegisterAPIView(APIView):
    def post(self, request):
        serializer = ClientRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'detail': 'Cliente cadastrado com sucesso.'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def client_location_map(request, pk):
    client = get_object_or_404(Client, pk=pk)
    return render(request, 'clients/client_map.html', {
        'client': client,
        'lat': client.latitude,
        'lon': client.longitude
    })