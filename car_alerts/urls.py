from django.urls import path
from . import views

urlpatterns = [
    # HTML
    path('alerts/list/', views.AlertListView.as_view(), name='alert_list'),
    path('alerts/<int:pk>/detail/', views.AlertDetailView.as_view(), name='alert_detail'),
    path('alerts/create/', views.AlertCreateView.as_view(), name='alert_create'),
    path('alert/<int:pk>/update/', views.AlertUpdateView.as_view(), name='alert_update'),
    path('alert/<int:pk>/delete/', views.AlertDeleteView.as_view(), name='alert_delete'),

    # API
    path('api/v1/alerts/', views.AlertCreateListAPIView.as_view(), name='alert-create-list-api-view'),
    path('api/v1/alerts/<int:id>/', views.AlertRetrieveUpdateDestroyAPIView.as_view(), name='alert-detail-api-view'),
]
 