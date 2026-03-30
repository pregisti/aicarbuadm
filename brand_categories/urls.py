from django.urls import path
from . import views


urlpatterns = [
    path('brand_categories/list/', views.BrandCategorieListView.as_view(), name='bdcategorie_list'),
    path('brand_categories/create/', views.BrandCategorieCreateView.as_view(), name='bdcategorie_create'),
    path('brand_categories/<int:pk>/detail/', views.BrandCategorieDetailView.as_view(), name='bdcategorie_detail'),
    path('brand_categories/<int:pk>/update/', views.BrandCategorieUpdateView.as_view(), name='bdcategorie_update'),
    path('brand_categories/<int:pk>/delete/', views.BrandCategorieDeleteView.as_view(), name='bdcategorie_delete'),

    path('api/v1/brand_categories/', views.BrandCategorieCreateListAPIView.as_view(), name='bdcategorie-create-list-api-view'),
    path('api/v1/brand_categories/<int:pk>/', views.BrandCategorieRetrieveUpdateDestroyApiView.as_view(), name='bdcategorie-detail-api-view'),
] 