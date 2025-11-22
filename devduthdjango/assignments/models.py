from django.db import models
from base_folder.models import AbstractModel


class Assignment(AbstractModel):
    """
    Assignment created by faculty for a course.
    """
    course = models.ForeignKey(
        "academics.Course",
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateTimeField()

    def __str__(self):
        return f"{self.title} ({self.course.code})"
