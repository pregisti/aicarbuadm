from django.urls import path
from . import views

urlpatterns = [
    # HTML
    path('mileages/list/', views.MileageListView.as_view(), name='mileage_list'),
    path('mileages/create/', views.MileageCreateView.as_view(), name='mileage_create'),
    path('mileages/<int:pk>/detail/', views.MileageDetailView.as_view(), name='mileage_detail'),
    path('mileages/<int:pk>/update/', views.MileageUpdateView.as_view(), name='mileage_update'),
    path('mileages/<int:pk>/delete/', views.MileageDeleteView.as_view(), name='mileage_delete'),

    # API
    path('api/v1/mileages/', views.MileageCreateListAPIView.as_view(), name='mileage-create-list-api-view'),
    path('api/v1/mileages/<int:id>/', views.MileageRetrieveUpdateDestroyAPIView.as_view(), name='mileage-detail-api-view'),
]
