from django.urls import path
from transactions import views

urlpatterns = [
    path("submissions/", views.SubmissionListCreateView.as_view(), name="submission-list"),
    path("submissions/<uuid:pk>/", views.SubmissionDetailView.as_view(), name="submission-detail"),
]
