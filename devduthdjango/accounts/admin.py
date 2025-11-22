from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(SimpleHistoryAdmin):
    list_display = ("full_name", "role", "user", "created_at")
    search_fields = ("full_name", "user__username", "user__email")
    list_filter = ("role",)
