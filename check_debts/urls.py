from django.urls import path
from .views import TaxCheckView


urlpatterns = [
    path('check-debts/', TaxCheckView.as_view(), name='check_debts'),
]
