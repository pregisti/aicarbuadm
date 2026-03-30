from django.urls import path
from . import views

urlpatterns = [
    path('api/v1/dashboards/list/', views.DashboardListView.as_view(), name='dashboard_list'),
    path('api/v1/dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('api/v1/create/', views.DashboardCreateView.as_view(), name='dashboard_create'),
    path('api/v1/<int:pk>/update/', views.DashboardUpdateView.as_view(), name='dashboard_update'),
    path('api/v1/<int:pk>/detail/', views.DashboardDetailView.as_view(), name='dashboard_detail'),   
]
 