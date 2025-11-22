from rest_framework import serializers
from academics.models import (
    Course,
    Semester,
    Subject,
    TechSkill,
    Enrollment,
)
from students.serializers import StudentSerializer


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            "uuid",
            "code",
            "title",
            "credit",
            "created_at",
            "modified_at",
        ]


class SemesterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Semester
        fields = [
            "uuid",
            "name",
            "order",
            "created_at",
            "modified_at",
        ]


class SubjectSerializer(serializers.ModelSerializer):
    semester = SemesterSerializer()

    class Meta:
        model = Subject
        fields = [
            "uuid",
            "title",
            "code",
            "semester",
            "created_at",
            "modified_at",
        ]


class TechSkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = TechSkill
        fields = [
            "uuid",
            "name",
            "description",
            "created_at",
            "modified_at",
        ]


class EnrollmentSerializer(serializers.ModelSerializer):
    student = StudentSerializer()
    course = CourseSerializer()

    class Meta:
        model = Enrollment
        fields = [
            "uuid",
            "student",
            "course",
            "semester",
            "created_at",
            "modified_at",
        ]
