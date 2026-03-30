# geoapi/urls.py

from django.urls import path
from .views import partners_proximos

urlpatterns = [
    path('api/v1/partners-proximos/', partners_proximos, name='partners_proximos'),
]
