from django.urls import path
from . import views

urlpatterns = [
    path('budgets/list/', views.BudgetListView.as_view(), name='budget_list'),
    path('budgets/<int:pk>/detail/', views.BudgetDetailView.as_view(), name='budget_detail'),

    path('api/v1/budgets/', views.BudgetCreateListAPIView.as_view(), name='budget-create-list-api-view'),
    path('api/v1/budgets/<str:number_os>/', views.BudgetRetrieveUpdateDestroyApiView.as_view(), name='budget-detail-api-view'),
    path('api/v1/os/', views.OSCreateAPIView.as_view(), name='create_os'),
    #path('api/v1/budgets/<int:pk>/', views.BudgetRetrieveUpdateDestroyApiView.as_view(), name='budget-detail-api-view'), 
]   