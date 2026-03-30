from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import requests
from .serializers import InsuranceQuoteRequestSerializer
from .models import InsuranceQuote
from .forms import InsuranceQuoteSearchForm
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin


class InsuranceQuoteView(APIView):
    permission_required = 'quotations.view_quotation'
    
    def post(self, request, *args, **kwargs):
        serializer = InsuranceQuoteRequestSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data

            # Montar o payload no formato esperado pelo MOC SeguraNois
            payload = {
                "vehicle": {
                    "plates": data["vehicle"]["plates"],
                    "type": data["vehicle"]["type"],
                    "brand": data["vehicle"]["brand"],
                    "model": data["vehicle"]["model"],
                    "year": data["vehicle"]["year"],
                    "market_value": data["vehicle"]["market_value"],
                    "is_armored": data["vehicle"]["is_armored"],
                    "is_adapted": data["vehicle"]["is_adapted"],
                },
                "owner": {
                    "name": data["owner"]["name"],
                    "cpf": data["owner"]["cpf"],
                    "age": data["owner"]["age"],
                    "gender": data["owner"]["gender"],
                    "marital_status": data["owner"]["marital_status"],
                    "zipcode": data["owner"]["zipcode"]
                },
                "usage": {
                    "type": data["usage"]["type"],
                    "estimated_km_per_year": data["usage"]["estimated_km_per_year"],
                    "garage_type": data["usage"]["garage_type"]
                },
                "coverage": {
                    "coverages": data["coverage"]["coverages"],
                    "deductible_value": data["coverage"]["deductible_value"],
                    "assistances": data["coverage"]["assistances"]
                },
                "history": {
                    "bonus_class": data["history"]["bonus_class"],
                    "previous_claims": data["history"]["previous_claims"]
                }
            }

            try:
                response = requests.post("http://127.0.0.1:8001/api/v1/insurance/quote/", json=payload)
                response_data = response.json()
                
                # grava a cotação no BD
                InsuranceQuote.objects.create(
                    proposal_number=response_data.get("proposal_number"),
                    plates=response_data.get("vehicle_plates"),
                    name=response_data.get("name"),
                    cpf=response_data.get("cpf"),
                    status=response_data.get("status"),
                    quote_value=response_data.get("quote_value"),  # <-- aqui também
                    insurer="SeguraNois",
                    response_data=response_data
                )

                return Response(response_data, status=response.status_code)
            
            except requests.exceptions.HTTPError as http_err:
                return Response({"error": f"Erro HTTP: {http_err}", "status_code": response.status_code}, status=status.HTTP_502_BAD_GATEWAY)
            except requests.RequestException as err:
                return Response({"error": str(err)}, status=status.HTTP_502_BAD_GATEWAY)

# view de listagem de cotações
class QuoteListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = InsuranceQuote
    template_name = 'quote_list.html'
    context_object_name = "quotation"
    permission_required = "quotations.view_insurancequote"

    def get_queryset(self):
        queryset = InsuranceQuote.objects.all()
        self.form = InsuranceQuoteSearchForm(self.request.GET or None)

        if self.form.is_valid():
            owner_zipcode = self.form.cleaned_data.get('owner_zipcode')
            vehicle_type = self.form.cleaned_data.get('vehicle_type')
            status = self.form.cleaned_data.get('status')

            if owner_zipcode:
                queryset = queryset.filter(owner_zipcode__icontains=owner_zipcode)
            if vehicle_type:
                queryset = queryset.filter(vehicle_type__icontains=vehicle_type)
            if status:
                queryset = queryset.filter(status=status)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = getattr(self, 'form', InsuranceQuoteSearchForm())
        return context