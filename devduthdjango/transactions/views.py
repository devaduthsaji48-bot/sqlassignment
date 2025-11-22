from rest_framework import generics
from rest_framework.permissions import SAFE_METHODS, BasePermission
from transactions.models import AssignmentSubmission
from transactions.serializers import SubmissionSerializer


class AdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class SubmissionListCreateView(generics.ListCreateAPIView):
    queryset = AssignmentSubmission.objects.select_related(
        "assignment",
        "student",
        "student__profile",
        "assignment__course",
    ).all()
    serializer_class = SubmissionSerializer
    permission_classes = [AdminOrReadOnly]


class SubmissionDetailView(generics.RetrieveUpdateAPIView):
    queryset = AssignmentSubmission.objects.select_related(
        "assignment",
        "student",
        "student__profile",
        "assignment__course",
    ).all()
    serializer_class = SubmissionSerializer
    permission_classes = [AdminOrReadOnly]
