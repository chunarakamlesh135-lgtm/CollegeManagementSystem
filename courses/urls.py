from django.urls import path
from . import views

urlpatterns = [
        path('register/', views.course_register, name='course_register'),
        path('list/', views.course_list, name='course_list'),
        path('edit/<int:id>/', views.edit_course, name='edit_course'),
        path('delete/<int:id>/', views.delete_course, name='delete_course'),
]