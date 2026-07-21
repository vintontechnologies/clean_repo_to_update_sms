from django.db import models
from django.utils import timezone

from classes.models import (
    AcademicYear,
    AcademicTerm,
    ClassRoom,
)


# =====================================
# SUBJECT
# =====================================

class Subject(models.Model):

    code = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(
        max_length=100
    )

    short_name = models.CharField(
        max_length=20,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    pass_mark = models.PositiveIntegerField(
        default=40
    )

    total_marks = models.PositiveIntegerField(
        default=100
    )

    is_compulsory = models.BooleanField(
        default=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        default=timezone.now,
        editable=False
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.code})"


# =====================================
# CLASS SUBJECT
# =====================================

class ClassSubject(models.Model):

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
        on_delete=models.CASCADE,
        related_name="subjects"
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    is_examined = models.BooleanField(
        default=True
    )

    is_active = models.BooleanField(
        default=True
    )

    remarks = models.CharField(
        max_length=200,
        blank=True
    )

    created_at = models.DateTimeField(
        default=timezone.now,
        editable=False
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = [
            "classroom",
            "subject",
        ]

        unique_together = (
            "academic_year",
            "academic_term",
            "classroom",
            "subject",
        )

    def __str__(self):
        return f"{self.classroom} - {self.subject}"