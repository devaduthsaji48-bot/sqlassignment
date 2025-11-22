from django.db import models
from base_folder.models import AbstractModel
from accounts.models import Profile


class Student(AbstractModel):
    """
    Student entity linked to a Profile.
    """
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE, related_name="student_detail")
    register_no = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=80)
    year = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.profile.full_name} - {self.register_no}"
