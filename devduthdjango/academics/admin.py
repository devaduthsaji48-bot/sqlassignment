from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from .models import Course, Semester, Subject, TechSkill


@admin.register(Course)
class CourseAdmin(SimpleHistoryAdmin):
    list_display = ("code", "title", "credit", "created_at")
    search_fields = ("code", "title")


@admin.register(Semester)
class SemesterAdmin(SimpleHistoryAdmin):
    list_display = ("name", "order", "created_at")
    ordering = ("order",)


@admin.register(Subject)
class SubjectAdmin(SimpleHistoryAdmin):
    list_display = ("code", "title", "semester", "created_at")
    search_fields = ("code", "title", "semester__name")


@admin.register(TechSkill)
class TechSkillAdmin(SimpleHistoryAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)
