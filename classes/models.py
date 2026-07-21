from django.db import models
from django.core.exceptions import ValidationError


# ==========================================
# ACADEMIC YEAR
# ==========================================

class AcademicYear(models.Model):

    name = models.CharField(
        max_length=20,
        unique=True
    )

    is_active = models.BooleanField(
        default=False
    )

    class Meta:
        ordering = ["-name"]

    def __str__(self):
        return self.name

    def clean(self):
        if self.is_active:
            if AcademicYear.objects.filter(
                is_active=True
            ).exclude(pk=self.pk).exists():
                raise ValidationError(
                    "Only one Academic Year can be active."
                )


# ==========================================
# ACADEMIC TERM
# ==========================================

class AcademicTerm(models.Model):

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
        related_name="terms"
    )

    name = models.CharField(
        max_length=50
    )

    term_order = models.PositiveSmallIntegerField()

    start_date = models.DateField()

    end_date = models.DateField()

    is_active = models.BooleanField(
        default=False
    )

    class Meta:
        ordering = ["term_order"]

        unique_together = (
            "academic_year",
            "term_order",
        )

    def __str__(self):
        return f"{self.name} ({self.academic_year})"

    def clean(self):
        if self.is_active:
            if AcademicTerm.objects.filter(
                is_active=True
            ).exclude(pk=self.pk).exists():
                raise ValidationError(
                    "Only one Academic Term can be active."
                )


# ==========================================
# CLASS LEVEL
# ==========================================

class ClassLevel(models.Model):

    name = models.CharField(
        max_length=50,
        unique=True
    )

    code = models.CharField(
        max_length=10,
        unique=True,
        help_text="Example: PP1, PP2, G1, G2, G3..."
    )

    order = models.PositiveIntegerField(
        default=1
    )

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


# ==========================================
# STREAM
# ==========================================

class Stream(models.Model):

    name = models.CharField(
        max_length=30,
        unique=True
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# ==========================================
# CLASSROOM
# ==========================================

class ClassRoom(models.Model):

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
        related_name="classrooms"
    )

    class_level = models.ForeignKey(
        ClassLevel,
        on_delete=models.CASCADE,
        related_name="classrooms"
    )

    stream = models.ForeignKey(
        Stream,
        on_delete=models.CASCADE,
        related_name="classrooms"
    )

    capacity = models.PositiveIntegerField(
        default=50
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = [
            "class_level__order",
            "stream__name",
        ]

        unique_together = (
            "academic_year",
            "class_level",
            "stream",
        )

    def __str__(self):
        return (
            f"{self.class_level.name} "
            f"{self.stream.name}"
        )