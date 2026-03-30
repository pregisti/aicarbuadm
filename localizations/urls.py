from django.urls import path
from .views import findByCep

urlpatterns = [
    path('', findByCep, name='find_By_Cep'),
]