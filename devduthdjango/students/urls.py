from django.urls import path
from students import views

urlpatterns = [
    path("students/", views.StudentListCreateView.as_view(), name="student-list"),
    path("students/<uuid:pk>/", views.StudentDetailView.as_view(), name="student-detail"),
]
