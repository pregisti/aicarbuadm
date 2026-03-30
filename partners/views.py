from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics
from localizations.utils import get_lat_lon_by_cep

 
class PartnerListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.Partner
    template_name = 'partner_list.html'
    context_object_name = 'partners'
    paginate_by = 10
    permission_required = 'partners.view_partner'

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context
    
class PartnerCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Partner
    template_name = 'partner_create.html'
    form_class = forms.PartnerForm
    success_url = reverse_lazy('partner_list')
    permission_required = 'partners.add_partner'

    def form_valid(self, form):
        partner = form.save(commit=False)
        lat, lon = get_lat_lon_by_cep(partner.zip_code)

        if lat and lon:
            # Garante que vai salvar como float com ponto
            partner.latitude = float(str(lat).replace(',', '.'))
            partner.longitude = float(str(lon).replace(',', '.'))

        partner.save()
        return super().form_valid(form)

class PartnerDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Partner
    template_name = 'partner_detail.html'
    permission_required = 'partners.view_partner'

class PartnerUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Partner
    template_name = 'partner_update.html'
    form_class = forms.PartnerForm
    success_url = reverse_lazy('partner_list')
    permission_required = 'partners.change_partner'

class PartnerDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = models.Partner
    template_name = 'partner_delete.html'
    success_url = reverse_lazy('partner_list')
    permission_required = 'partners.delete_partner'
