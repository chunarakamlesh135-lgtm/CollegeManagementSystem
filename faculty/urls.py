from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_faculty, name='add_faculty'),
    path('list/', views.faculty_list, name='faculty_list'),
    path('edit/<int:id>/', views.edit_faculty, name='edit_faculty'),
    path('delete/<int:id>/', views.delete_faculty, name='delete_faculty'),
    path('dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('detail/<int:id>/', views.faculty_detail, name='faculty_detail'),
]