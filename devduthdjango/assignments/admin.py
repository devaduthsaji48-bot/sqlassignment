from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from .models import Assignment


@admin.register(Assignment)
class AssignmentAdmin(SimpleHistoryAdmin):
    list_display = ("title", "course", "due_date", "created_at")
    search_fields = ("title", "course__code")
    list_filter = ("course",)
