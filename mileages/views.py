from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics
from .models import MileageHistory
from django.urls import reverse_lazy
from . import serializers
from . import forms


# Views HTML
class MileageCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = MileageHistory
    template_name = "mileage_create.html"
    context_object_name = "mileages"
    paginated_by = 10
    permission_required = "mileages.add_miliage"
    success_url = reverse_lazy('mileage_list')

class MileageListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = MileageHistory
    template_name = "mileage_list.html"
    context_object_name = "mileages"
    paginate_by = 10
    permission_required = "mileages.view_mileage"


class MileageDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = MileageHistory
    template_name = "mileage_detail.html"
    context_object_name = "mileage"
    permission_required = 'mileages.view_mileage'

class MileageUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = MileageHistory
    template_name = "mileage_update.html"
    form_class = forms.MileagesForm
    success_url = reverse_lazy('mileage_list')
    permission_required = 'mileages.change_mileage'

class MileageDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = MileageHistory
    template_name = 'mileage_delete.html'
    success_url = reverse_lazy('mileage_list')
    permission_required = 'mileages.delete_mileage'    

# API Views
class MileageCreateListAPIView(generics.ListCreateAPIView):
    queryset = MileageHistory.objects.all().order_by("-created_at")
    serializer_class = serializers.MileageSerializer


class MileageRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    lookup_field = "id"
    queryset = MileageHistory.objects.all()
    serializer_class = serializers.MileageSerializer
