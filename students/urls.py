from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.student_register, name='student_register'),
    path('list/', views.student_list, name='student_list'),
    path('profile/<int:id>/', views.student_profile, name='student_profile'),
    path('edit/<int:id>', views.edit_student, name='edit_student'),
    path('delete/<int:id>', views.delete_student, name='delete_student'),
    path('export-excel/', views.export_students_excel, name='export_students_excel'),
    path('export-pdf/', views.export_students_pdf, name='export_students_pdf'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]