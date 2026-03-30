from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from .models import CarAlert
from django.urls import reverse_lazy
from . import serializers, forms
from .serializers import AlertSerializer


# Views HTML
class AlertListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = CarAlert
    template_name = "alert_list.html"
    context_object_name = "alerts"
    paginate_by = 10
    permission_required = "alerts.view_alert"


class AlertCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = CarAlert
    template_name = "alert_create.html"
    form_class = forms.AlertForm
    success_url = reverse_lazy('alert_list') 
    permission_required = 'alerts.add_alert'

class AlertDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = CarAlert
    template_name = "alert_detail.html"
    AlertDetailView = "alerts.view_alert"
    context_object_name = "caralerts"
    permission_required = 'alerts.view_alert'


class AlertUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = CarAlert
    template_name = "alert_update.html"
    form_class = forms.AlertForm
    success_url = reverse_lazy('alert_list')
    permission_required = 'alerts.change_alert'

class AlertDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = CarAlert
    template_name = 'alert_delete.html'
    success_url = reverse_lazy('alert_list')
    permission_required = 'alerts.delete_alert'


# API Views
class AlertCreateListAPIView(generics.ListCreateAPIView):
    queryset = CarAlert.objects.all().order_by("-created_at")
    queryset = CarAlert.objects.all().order_by("car")
    serializer_class = AlertSerializer


class AlertRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    lookup_field = "id"
    queryset = CarAlert.objects.all()
    serializer_class = AlertSerializer
  