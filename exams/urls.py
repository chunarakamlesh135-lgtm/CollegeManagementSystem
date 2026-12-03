from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.exam_register, name='exam_register'),
    path('list/', views.exam_list, name='exam_list'),
    path('edit/<int:id>/', views.edit_exam, name='edit_exam'),
    path('delete/<int:id>/', views.delete_exam, name='delete_exam'),
    path('marks-entry/', views.marks_entry, name='marks_entry'),
    path('marks-list/', views.marks_list, name='marks_list'),
    path('marks-edit/<int:id>/', views.edit_marks, name='edit_marks'),
    path('marks-delete/<int:id>/', views.delete_marks, name='delete_marks'),
    path('result-dashboard/', views.student_result_dashboard, name='student_result_dashboard'),
]