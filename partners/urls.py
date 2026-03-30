from django.urls import path
from . import views

urlpatterns = [
    path('partners/list/', views.PartnerListView.as_view(), name='partner_list'),
    path('partners/create/', views.PartnerCreateView.as_view(), name='partner_create'),
    path('partners/<int:pk>/detail/', views.PartnerDetailView.as_view(), name='partner_detail'),
    path('partners/<int:pk>/update/', views.PartnerUpdateView.as_view(), name='partner_update'),
    path('partners/<int:pk>/delete/', views.PartnerDeleteView.as_view(), name='partner_delete'),
]