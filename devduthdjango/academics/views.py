from rest_framework import generics
from rest_framework.permissions import SAFE_METHODS, BasePermission
from academics.models import Course, Semester, Subject, TechSkill, Enrollment
from academics.serializers import (
    CourseSerializer,
    SemesterSerializer,
    SubjectSerializer,
    TechSkillSerializer,
    EnrollmentSerializer,
)


class AdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [AdminOrReadOnly]


class CourseDetailView(generics.RetrieveUpdateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [AdminOrReadOnly]


class SemesterListCreateView(generics.ListCreateAPIView):
    queryset = Semester.objects.all().order_by("order")
    serializer_class = SemesterSerializer
    permission_classes = [AdminOrReadOnly]


class SemesterDetailView(generics.RetrieveUpdateAPIView):
    queryset = Semester.objects.all()
    serializer_class = SemesterSerializer
    permission_classes = [AdminOrReadOnly]


class SubjectListCreateView(generics.ListCreateAPIView):
    queryset = Subject.objects.select_related("semester").all()
    serializer_class = SubjectSerializer
    permission_classes = [AdminOrReadOnly]


class SubjectDetailView(generics.RetrieveUpdateAPIView):
    queryset = Subject.objects.select_related("semester").all()
    serializer_class = SubjectSerializer
    permission_classes = [AdminOrReadOnly]


class TechSkillListCreateView(generics.ListCreateAPIView):
    queryset = TechSkill.objects.all()
    serializer_class = TechSkillSerializer
    permission_classes = [AdminOrReadOnly]


class TechSkillDetailView(generics.RetrieveUpdateAPIView):
    queryset = TechSkill.objects.all()
    serializer_class = TechSkillSerializer
    permission_classes = [AdminOrReadOnly]


class EnrollmentListCreateView(generics.ListCreateAPIView):
    queryset = Enrollment.objects.select_related("student", "course").all()
    serializer_class = EnrollmentSerializer
    permission_classes = [AdminOrReadOnly]


class EnrollmentDetailView(generics.RetrieveUpdateAPIView):
    queryset = Enrollment.objects.select_related("student", "course").all()
    serializer_class = EnrollmentSerializer
    permission_classes = [AdminOrReadOnly]
