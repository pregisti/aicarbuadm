from django.urls import path
from . import views


#uma URL somente vai funcionar se a view estiver criada corretamente, pois ele chama a view para executar as devidas ações
urlpatterns = [
    path('cars/list/', views.CarListView.as_view(), name='car_list'),
    path('cars/create/', views.CarCreateView.as_view(), name='car_create'),
    path('cars/<int:pk>/detail/', views.CarDetailView.as_view(), name='car_detail'),
    path('cars/<int:pk>/update/', views.CarUpdateView.as_view(), name='car_update'),
    path('cars/<int:pk>/delete/', views.CarDeleteView.as_view(), name='car_delete'),
    
    #aqui abaixo, são as urls a serem usadas em chamadas via API, assim o fullstack fica completo podendo também ser utilizado para uso via API
    path('api/v1/cars/', views.CarCreateListAPIView.as_view(), name='car-create-list-api-view'),
    path('api/v1/cars/<int:pk>/', views.CarRetrieveUpdateDestroyApiView.as_view(), name='car-detail-api-view'),
]