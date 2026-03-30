"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.shortcuts import render
from . import views
from django.contrib.auth import views as auth_views
from authentication.views import CustomTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'), 
    path('', views.home, name='home'),
    path('', include('authentication.urls')),

    #------- urls criadas pelo dev ------------------------------#
    path('', include('partners.urls')),
    path('', include('categories.urls')),
    path('', include('suppliers.urls')),
    path('', include('budgets.urls')),
    path('', include('payment_methods.urls')),
    path('', include('cars.urls')),
    path('', include('brands.urls')),
    path('', include('clients.urls')),
    path('', include('localizations.urls')),
    path('', include('geoapi.urls')),
    path('', include('promos.urls')),
    path('', include('services.urls')),
    path('', include('products.urls')),
    path('', include('brand_categories.urls')),
    path('', include('check_debts.urls')),
    path("api/token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path('', include('quotations.urls')),
    path('', include('dashboard.urls')),
    path('', include('car_alerts.urls')),
    path('', include('mileages.urls')),

]
