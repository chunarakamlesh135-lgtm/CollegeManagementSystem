from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.fee_register, name='fee_register'),
    path('list/', views.fee_list, name='fee_list'),
    path('edit/<int:id>/', views.edit_fee, name='edit_fee'),
    path('delete/<int:id>/', views.delete_fee, name='delete_fee'),
]