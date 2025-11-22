from rest_framework import serializers
from transactions.models import AssignmentSubmission
from assignments.serializers import AssignmentSerializer
from students.serializers import StudentSerializer


class SubmissionSerializer(serializers.ModelSerializer):
    assignment = AssignmentSerializer()
    student = StudentSerializer()

    class Meta:
        model = AssignmentSubmission
        fields = [
            "uuid",
            "assignment",
            "student",
            "file_upload",
            "submitted_at",
            "score",
            "feedback",
            "status",
            "created_at",
            "modified_at",
        ]
