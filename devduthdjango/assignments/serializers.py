from rest_framework import serializers
from assignments.models import Assignment
from academics.models import Course
from academics.serializers import CourseSerializer


class AssignmentSerializer(serializers.ModelSerializer):
    # For writes: send course UUID here
    course = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        write_only=True
    )
    # For reads: full course details here
    course_detail = CourseSerializer(source="course", read_only=True)

    class Meta:
        model = Assignment
        fields = [
            "uuid",
            "course",         # write-only (UUID)
            "course_detail",  # read-only (nested)
            "title",
            "description",
            "due_date",
            "created_at",
            "modified_at",
        ]
