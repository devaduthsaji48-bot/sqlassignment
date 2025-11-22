from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from .models import Student


@admin.register(Student)
class StudentAdmin(SimpleHistoryAdmin):
    list_display = ("profile", "register_no", "department", "year", "created_at")
    search_fields = ("profile__full_name", "register_no", "department")
    list_filter = ("department", "year")
