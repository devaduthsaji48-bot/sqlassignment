from rest_framework import generics
from rest_framework.permissions import BasePermission, SAFE_METHODS
from assignments.models import Assignment
from assignments.serializers import AssignmentSerializer
from accounts.models import Profile


class AssignmentPermission(BasePermission):
    """
    Permissions:
    - GET (safe methods): only students OR admin
    - POST/PUT/PATCH/DELETE: only faculty OR admin
    """

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        # superuser / staff = full access
        if user.is_staff:
            return True

        try:
            role = user.profile.role
        except Profile.DoesNotExist:
            role = None

        # Read-only methods
        if request.method in SAFE_METHODS:
            return role == "student"

        # Write methods (create/update/delete)
        return role == "faculty"


class AssignmentListCreateView(generics.ListCreateAPIView):
    queryset = Assignment.objects.select_related("course").all()
    serializer_class = AssignmentSerializer
    permission_classes = [AssignmentPermission]


class AssignmentDetailView(generics.RetrieveUpdateAPIView):
    queryset = Assignment.objects.select_related("course").all()
    serializer_class = AssignmentSerializer
    permission_classes = [AssignmentPermission]
