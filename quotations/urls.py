from django.urls import path
from . import views

urlpatterns = [
    path('api/v1/insurance/quote/', views.InsuranceQuoteView.as_view(), name='request_insurance_quote'),
    #path('insurance/quote/request/', views.QuoteRequestView.as_view(), name='quote_request'),
    path('insurance/quote/list/', views.QuoteListView.as_view(), name='quote_list'),
]
