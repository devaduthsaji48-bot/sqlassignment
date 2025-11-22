from django.urls import path
from academics import views

urlpatterns = [
    path("courses/", views.CourseListCreateView.as_view(), name="course-list"),
    path("courses/<uuid:pk>/", views.CourseDetailView.as_view(), name="course-detail"),

    path("semesters/", views.SemesterListCreateView.as_view(), name="semester-list"),
    path("semesters/<uuid:pk>/", views.SemesterDetailView.as_view(), name="semester-detail"),

    path("subjects/", views.SubjectListCreateView.as_view(), name="subject-list"),
    path("subjects/<uuid:pk>/", views.SubjectDetailView.as_view(), name="subject-detail"),

    path("tech-skills/", views.TechSkillListCreateView.as_view(), name="techskill-list"),
    path("tech-skills/<uuid:pk>/", views.TechSkillDetailView.as_view(), name="techskill-detail"),
]
