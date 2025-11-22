from rest_framework import serializers
from students.models import Student
from accounts.serializers import ProfileSerializer


class StudentSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()

    class Meta:
        model = Student
        fields = [
            "uuid",
            "profile",
            "register_no",
            "department",
            "year",
            "created_at",
            "modified_at",
        ]
