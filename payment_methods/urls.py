from django.urls import path
from . import views


urlpatterns = [
    path('paymentMethod/list/', views.PaymentMethodListView.as_view(), name='paymentMethod_list'),
    path('paymentMethod/create/', views.PaymentMethodCreateView.as_view(), name='paymentMethod_create'),
    path('paymentMethod/<int:pk>/detail/', views.PaymentMethodDetailView.as_view(), name='paymentMethod_detail'),
    path('paymentMethod/<int:pk>/update/', views.PaymentMethodUpdateView.as_view(), name='paymentMethod_update'),
    #path('brands/<int:pk>/delete/', views.BrandDeleteView.as_view(), name='brand_delete'),

    #path('api/v1/brands/', views.BrandCreateListAPIView.as_view(), name='brand-create-list-api-view'),
    #path('api/v1/brands/<int:pk>/', views.BrandRetrieveUpdateDestroyApiView.as_view(), name='brand-detail-api-view'),
] 