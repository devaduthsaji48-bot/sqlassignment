from django.db import models
from base_folder.models import AbstractModel
from django.contrib.auth.models import User


class Profile(AbstractModel):
    """
    Extended profile for authentication and user categorization.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    full_name = models.CharField(max_length=120)
    role = models.CharField(
        max_length=30,
        choices=[
            ("admin", "Admin"),
            ("student", "Student"),
            ("faculty", "Faculty"),
        ],
    )

    def __str__(self):
        return f"{self.full_name} ({self.role})"
