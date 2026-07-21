from django.db import models

from students.models import Student
from teachers.models import Teacher
from subjects.models import Subject

from classes.models import (
    AcademicYear,
    AcademicTerm,
    ClassRoom,
)


# =====================================
# EXAM TYPE
# =====================================

class ExamType(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    code = models.CharField(
        max_length=20,
        unique=True
    )

    weight = models.PositiveIntegerField(
        default=100,
        help_text="Percentage contribution to final grade."
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# =====================================
# EXAM
# =====================================

class Exam(models.Model):

    exam_type = models.ForeignKey(
        ExamType,
        on_delete=models.CASCADE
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

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    exam_name = models.CharField(
        max_length=150
    )

    exam_date = models.DateField()

    total_marks = models.PositiveIntegerField(
        default=100
    )

    is_published = models.BooleanField(
        default=False
    )

    remarks = models.CharField(
        max_length=200,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = [
            "-exam_date",
            "classroom",
            "subject",
        ]

        unique_together = (
            "exam_type",
            "academic_year",
            "academic_term",
            "classroom",
            "subject",
        )

    def __str__(self):
        return (
            f"{self.exam_name} - "
            f"{self.classroom} - "
            f"{self.subject}"
        )


# =====================================
# EXAM RESULT
# =====================================

class ExamResult(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="results",
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name="results",
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    marks = models.DecimalField(
        max_digits=5,
        decimal_places=2,
    )

    grade = models.CharField(
        max_length=3,
        blank=True,
    )

    remarks = models.CharField(
        max_length=100,
        blank=True,
    )

    entered_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "student",
            "exam",
        ]

        unique_together = (
            "student",
            "exam",
        )

    @property
    def subject(self):
        return self.exam.subject

    def calculate_grade(self):

        mark = float(self.marks)

        if mark >= 80:
            return "A", "Excellent"
        elif mark >= 75:
            return "A-", "Excellent"
        elif mark >= 70:
            return "B+", "Very Good"
        elif mark >= 65:
            return "B", "Good"
        elif mark >= 60:
            return "B-", "Good"
        elif mark >= 55:
            return "C+", "Fair"
        elif mark >= 50:
            return "C", "Fair"
        elif mark >= 45:
            return "C-", "Needs Improvement"
        elif mark >= 40:
            return "D+", "Needs Improvement"
        elif mark >= 35:
            return "D", "Poor"
        else:
            return "E", "Fail"

    def save(self, *args, **kwargs):
        self.grade, self.remarks = self.calculate_grade()
        super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.student} | "
            f"{self.exam.subject} | "
            f"{self.marks}"
        )
    

class StudentResultSummary(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="result_summaries",
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name="result_summaries",
    )

    total_marks = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        default=0,
    )

    average_marks = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0,
    )

    grade = models.CharField(
        max_length=3,
        blank=True,
    )

    position = models.PositiveIntegerField(
        default=0,
    )

    subjects_done = models.PositiveIntegerField(
        default=0,
    )

    teacher_remarks = models.CharField(
        max_length=200,
        blank=True,
    )

    headteacher_remarks = models.CharField(
        max_length=200,
        blank=True,
    )

    promoted = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "position",
            "-average_marks",
        ]

        unique_together = (
            "student",
            "exam",
        )

    def __str__(self):
        return (
            f"{self.student} - "
            f"{self.exam} "
            f"({self.average_marks}%)"
        )