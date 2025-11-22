from django.urls import path
from accounts import views

urlpatterns = [
    path("profiles/", views.ProfileListCreateView.as_view(), name="profile-list"),
    path("profiles/<uuid:pk>/", views.ProfileDetailView.as_view(), name="profile-detail"),
]
