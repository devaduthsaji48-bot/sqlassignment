from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from .models import AssignmentSubmission


@admin.register(AssignmentSubmission)
class AssignmentSubmissionAdmin(SimpleHistoryAdmin):
    list_display = ("assignment", "student", "status", "score", "submitted_at")
    list_filter = ("status",)
    search_fields = (
        "assignment__title",
        "student__profile__full_name",
        "student__register_no",
    )
