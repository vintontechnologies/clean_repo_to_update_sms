from django.db import models
from django.contrib.auth.models import User


class Teacher(models.Model):

    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    email = models.EmailField(unique=True)

    phone_number = models.CharField(max_length=20)

    employee_number = models.CharField(
        max_length=30,
        unique=True
    )

    passport = models.ImageField(
        upload_to="teacher_passports/",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class TeacherAllocation(models.Model):

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name="allocations"
    )

    academic_year = models.ForeignKey(
        "classes.AcademicYear",
        on_delete=models.CASCADE
    )

    academic_term = models.ForeignKey(
        "classes.AcademicTerm",
        on_delete=models.CASCADE
    )

    classroom = models.ForeignKey(
        "classes.ClassRoom",
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        "subjects.Subject",
        on_delete=models.CASCADE
    )

    class Meta:
        unique_together = (
            "teacher",
            "academic_year",
            "academic_term",
            "classroom",
            "subject",
        )

    def __str__(self):
        return f"{self.teacher} | {self.classroom} | {self.subject}"