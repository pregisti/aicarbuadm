from django.urls import path
from . import views


#uma URL somente vai funcionar se a view estiver criada corretamente, pois ele chama a view para executar as devidas ações
urlpatterns = [
    path('promos/list/', views.PromoListView.as_view(), name='promo_list'),
    path('promos/<int:pk>/detail/', views.PromoDetailView.as_view(), name='promo_detail'), 

    path('api/v1/promos/', views.PromoCreateListAPIView.as_view(), name='promo-create-list-api-view'),
    path('api/v1/promos/<str:number>/', views.PromoRetrieveUpdateDestroyApiView.as_view(), name='promo-detail-api-view'),

    path('promos/create/', views.PromoCreateView.as_view(), name='promo_create'),
    
    path('promos/<int:pk>/update/', views.PromoUpdateView.as_view(), name='promo_update'),
    path('promos/<int:pk>/delete/', views.PromoDeleteView.as_view(), name='promo_delete'),
    
    #aqui abaixo, são as urls a serem usadas em chamadas via API, assim o fullstack fica completo podendo também ser utilizado para uso via API
    
    
]