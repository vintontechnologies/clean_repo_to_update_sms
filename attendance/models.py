from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model

from students.models import Student
from classes.models import ClassRoom

User = get_user_model()


class AttendanceSession(models.TextChoices):
    MORNING = "Morning", "Morning"
    AFTERNOON = "Afternoon", "Afternoon"


class AttendanceStatus(models.TextChoices):
    PRESENT = "Present", "Present"
    ABSENT = "Absent", "Absent"
    LATE = "Late", "Late"
    EXCUSED = "Excused", "Excused"


class AttendanceRegister(models.Model):
    classroom = models.ForeignKey(
        ClassRoom,
        on_delete=models.CASCADE,
        related_name="attendance_registers"
    )

    attendance_date = models.DateField(
        default=timezone.now
    )

    session = models.CharField(
        max_length=20,
        choices=AttendanceSession.choices,
        default=AttendanceSession.MORNING
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-attendance_date"]

        unique_together = (
            "classroom",
            "attendance_date",
            "session",
        )

    def __str__(self):
        return f"{self.classroom} - {self.attendance_date}"


class StudentAttendance(models.Model):

    register = models.ForeignKey(
        AttendanceRegister,
        on_delete=models.CASCADE,
        related_name="records"
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        choices=AttendanceStatus.choices,
        default=AttendanceStatus.PRESENT
    )

    remarks = models.CharField(
        max_length=255,
        blank=True
    )

    marked_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["student__admission_number"]

        unique_together = (
            "register",
            "student",
        )

    def __str__(self):
        return f"{self.student} - {self.status}"