from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.student_form, name="student_add"),
    path("students/<int:pk>/edit/", views.student_form, name="student_edit"),
    path("students/<int:pk>/delete/", views.student_delete, name="student_delete"),
    path("attendance/", views.attendance, name="attendance"),
    path("reports/", views.report, name="report"),
    path("reports/<int:pk>/", views.student_report, name="student_report"),
]
