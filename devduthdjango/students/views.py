from rest_framework import generics
from rest_framework.permissions import SAFE_METHODS, BasePermission
from students.models import Student
from students.serializers import StudentSerializer


class AdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.select_related("profile", "profile__user").all()
    serializer_class = StudentSerializer
    permission_classes = [AdminOrReadOnly]


class StudentDetailView(generics.RetrieveUpdateAPIView):
    queryset = Student.objects.select_related("profile", "profile__user").all()
    serializer_class = StudentSerializer
    permission_classes = [AdminOrReadOnly]
