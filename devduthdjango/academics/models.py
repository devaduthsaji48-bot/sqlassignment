from django.db import models
from base_folder.models import AbstractModel


class Course(AbstractModel):
    """
    Course / subject handled under academics.
    """
    code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=150)
    credit = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.code} - {self.title}"


class Semester(AbstractModel):
    """
    Semester info (e.g., Semester 1, Semester 2).
    """
    name = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


class Subject(AbstractModel):
    """
    Subject inside a semester.
    """
    title = models.CharField(max_length=150)
    code = models.CharField(max_length=30)
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="subjects"
    )

    def __str__(self):
        return f"{self.code} - {self.title}"


class TechSkill(AbstractModel):
    """
    Technical skills mapping (for extra skills / labs etc).
    """
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Enrollment(AbstractModel):
    """
    Student enrollment to courses.
    (This can stay hidden from admin if you don't want to show it.)
    """
    student = models.ForeignKey(
        "students.Student",
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    semester = models.PositiveIntegerField()

    class Meta:
        unique_together = ("student", "course", "semester")

    def __str__(self):
        return f"{self.student.profile.full_name} enrolled in {self.course.title}"
