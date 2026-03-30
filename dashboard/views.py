# dashboard/api_views.py
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from . import models#, forms, serializers
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from rest_framework.exceptions import NotFound
from cars.models import Car
from .models import Dashboard
from .serializers import DashboardSerializer
from .signals import update_dashboard


class DashboardListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.Dashboard
    template_name = 'dashboard_list.html'
    context_object_name = 'dashboards'
    paginate_by = 10
    permission_required = 'dashboards.view_dashboard'

     # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        plate = self.request.GET.get('plates') #captura por name que vir na requisição

        if plate:
            queryset = queryset.filter(car__plates__icontains=plate) #ignora case sensitive, semelhante a like no sql

        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Exemplo: se quiser incluir estatísticas do dashboard
        # context['dashboard_metrics'] = metrics.get_dashboard_metrics()

        return context

# Esta view recebe como parâmetro a placa do carro, pesquisa no BD, chama o update_dashboard (no signals)
# para atualizar os dados antes de devolver
# retorna o dashboard serializado em json, é de leitura e consulta mas caso o dashboard
# esteja vazio para esta placa, ele cria um para o carro
class DashboardView(generics.RetrieveAPIView):
    serializer_class = DashboardSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user

        # tenta pegar o parâmetro da placa (opcional)
        plate = request.query_params.get("car")

        if plate:
            # 🔹 usuário passou a placa
            try:
                car = Car.objects.get(plates=plate, client__user=user)
            except Car.DoesNotExist:
                raise NotFound("Carro não encontrado ou não pertence a este usuário.")
        else:
            # 🔹 nenhum parâmetro -> pega os carros do usuário
            cars = Car.objects.filter(client__user=user)
            if not cars.exists():
                raise NotFound("Nenhum carro encontrado para este usuário.")
            elif cars.count() == 1:
                car = cars.first()
            else:
                # 🔹 mais de um carro: avisa para escolher
                return Response(
                    {"detail": "Mais de um carro encontrado. Informe a placa com ?car=XXX1234"},
                    status=400,
                )

        # atualiza o dashboard antes de responder
        update_dashboard(car)

        dashboard, _ = Dashboard.objects.get_or_create(car=car)
        serializer = DashboardSerializer(dashboard)
        return Response(serializer.data)
    

class DashboardCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Dashboard
    fields = ["car", "last_budget", "last_alert", "last_mileage"]  # ajuste os campos
    template_name = "dashboard_create.html"
    success_url = reverse_lazy("dashboard_list")
    permission_required = "dashboard.add_dashboard"


class DashboardUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Dashboard
    fields = ["car", "last_budget", "last_alert", "last_mileage"]  # ajuste os campos
    template_name = "dashboard_create.html"
    success_url = reverse_lazy("dashboard_list")
    permission_required = "dashboard.change_dashboard"

class DashboardDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Dashboard
    template_name = 'dashboard_detail.html'
    permission_required = 'dashboards.view_dashboard'
