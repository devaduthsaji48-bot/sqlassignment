from rest_framework import generics
from rest_framework.permissions import SAFE_METHODS, BasePermission
from accounts.models import Profile
from accounts.serializers import ProfileSerializer


class AdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class ProfileListCreateView(generics.ListCreateAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ProfileSerializer
    permission_classes = [AdminOrReadOnly]


class ProfileDetailView(generics.RetrieveUpdateAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ProfileSerializer
    permission_classes = [AdminOrReadOnly]
