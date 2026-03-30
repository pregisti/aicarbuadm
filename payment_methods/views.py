from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, DeleteView, UpdateView
from . import models, forms, serializers
from payment_methods.serializers import Payment_MethodSerializer
from payment_methods.models import PayMent_Method
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics 


class PaymentMethodListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.PayMent_Method
    template_name = 'paymentMethod_list.html'
    context_object_name = 'paymentMethods'
    paginate_by = 10
    permission_required = 'paymentMethods.view_paymentMethod'

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset =queryset.filter(name__icontains=name)

        return queryset
    
class PaymentMethodCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.PayMent_Method
    template_name = 'paymentMethod_create.html'
    form_class = forms.Payment_MethodForm
    success_url= reverse_lazy('paymentMethod_list')
    permission_required = 'paymentMethods.add_paymentMethod'

class PaymentMethodDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.PayMent_Method
    template_name = 'paymentMethod_detail.html'
    permission_required = 'paymentMethods.view_paymentMethod'

class PaymentMethodUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.PayMent_Method
    template_name = 'paymentMethod_update.html'
    form_class = forms.Payment_MethodForm
    success_url = reverse_lazy('paymentMethod_list')
    permission_required = 'paymentMethods.change_paymentMethod'