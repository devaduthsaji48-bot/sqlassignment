from django.db import models
from base_folder.models import AbstractModel


class AssignmentSubmission(AbstractModel):
    """
    Student submission for an assignment.
    """
    assignment = models.ForeignKey(
        "assignments.Assignment",
        on_delete=models.CASCADE,
        related_name="submissions"
    )
    student = models.ForeignKey(
        "students.Student",
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    file_upload = models.FileField(upload_to="submissions/")
    submitted_at = models.DateTimeField(auto_now_add=True)
    score = models.FloatField(null=True, blank=True)
    feedback = models.TextField(blank=True)

    STATUS_CHOICES = [
        ("submitted", "Submitted"),
        ("graded", "Graded"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="submitted")

    class Meta:
        unique_together = ('assignment', 'student')

    def __str__(self):
        return f"{self.student.profile.full_name} → {self.assignment.title}"
