from django.db import models

from students.models import Student
from classes.models import (
    AcademicYear,
    AcademicTerm,
    ClassRoom,
)


class StudentEnrollment(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE
    )

    academic_term = models.ForeignKey(
        AcademicTerm,
        on_delete=models.CASCADE
    )

    classroom = models.ForeignKey(
        ClassRoom,
        on_delete=models.CASCADE
    )

    admission_date = models.DateField(
        auto_now_add=True
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = [
            "student",
        ]

        unique_together = (
            "student",
            "academic_year",
            "academic_term",
        )

    def __str__(self):
        return (
            f"{self.student.admission_number} - "
            f"{self.classroom}"
        )