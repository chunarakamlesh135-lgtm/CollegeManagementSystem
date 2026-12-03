from django.urls import path
from . import views

urlpatterns = [
    path('mark/', views.mark_attendance, name='mark_attendance'),
    path('list/', views.attendance_list, name='attendance_list'),
    path('edit/<int:id>/', views.edit_attendance, name='edit_attendance'),
    path('delete/<int:id>/', views.delete_attendance, name='delete_attendance'),
    path('dashboard/', views.attendance_dashboard, name='attendance_dashboard'),
]