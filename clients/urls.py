from django.urls import path
from . import views


#uma URL somente vai funcionar se a view estiver criada corretamente, pois ele chama a view para executar as devidas ações
urlpatterns = [
    path('clients/list/', views.ClientListView.as_view(), name='client_list'),
    path('clients/create/', views.ClientCreateView.as_view(), name='client_create'),
    path('clients/<int:pk>/detail/', views.ClientDetailView.as_view(), name='client_detail'),
    path('clients/<int:pk>/update/', views.ClientUpdateView.as_view(), name='client_update'),
    path('clients/<int:pk>/delete/', views.ClientDeleteView.as_view(), name='client_delete'),
    path('clients/<int:pk>/mapa/', views.client_location_map, name='client_map'),
    
    #aqui abaixo, são as urls a serem usadas em chamadas via API, assim o fullstack fica completo podendo também ser utilizado para uso via API
    #path('api/v1/login/', views.EmailLoginView.as_view(), name='email_login'),
    path('api/v1/login/', views.TokenObtainPairView.as_view(), name='token_obtain_pair'),  # LOGIN
    path('api/v1/clients/', views.ClientCreateListAPIView.as_view(), name='client-create-list-api-view'),
    path('api/v1/clients/<int:pk>/', views.ClientRetrieveUpdateDestroyApiView.as_view(), name='client-detail-api-view'),
    path('api/v1/clients/register/', views.ClientRegisterAPIView.as_view(), name='client-register'),
    
]