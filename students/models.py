from datetime import date
import secrets
import string

from django.contrib.auth.models import User
from django.db import models

from classes.models import ClassRoom


# =====================================
# GENERATE TEMPORARY PASSWORD
# =====================================

def generate_temp_password(length=8):
    characters = string.ascii_letters + string.digits
    return "".join(
        secrets.choice(characters)
        for _ in range(length)
    )


# =====================================
# ADMISSION COUNTER
# =====================================

class AdmissionCounter(models.Model):

    class_level = models.ForeignKey(
        "classes.ClassLevel",
        on_delete=models.CASCADE
    )

    year = models.IntegerField()

    last_number = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = (
            "class_level",
            "year",
        )

    def __str__(self):
        return f"{self.class_level.code}/{self.year}"


# =====================================
# USER PROFILE
# =====================================

class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    must_change_password = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.user.username


# =====================================
# STUDENT
# =====================================

class Student(models.Model):

    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
    )

    STATUS_CHOICES = (
        ("Active", "Active"),
        ("Transferred", "Transferred"),
        ("Graduated", "Graduated"),
        ("Inactive", "Inactive"),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        blank=True,
        null=True
    )

    admission_number = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    first_name = models.CharField(max_length=100)

    middle_name = models.CharField(
        max_length=100,
        blank=True
    )

    last_name = models.CharField(max_length=100)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField()

    classroom = models.ForeignKey(
        ClassRoom,
        on_delete=models.PROTECT,
        related_name="students"
    )

    admission_date = models.DateField(
        default=date.today
    )

    passport = models.ImageField(
        upload_to="student_passports/",
        blank=True,
        null=True
    )

    temporary_password = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    is_password_changed = models.BooleanField(
        default=False
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Active"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def save(self, *args, **kwargs):

        creating = self.pk is None

        if not self.admission_number:

            class_level = self.classroom.class_level
            year = self.admission_date.year

            counter, created = AdmissionCounter.objects.get_or_create(
                class_level=class_level,
                year=year,
            )

            counter.last_number += 1
            counter.save()

            self.admission_number = (
                f"{class_level.code}/"
                f"{counter.last_number:04d}/"
                f"{year}"
            )

        super().save(*args, **kwargs)

        if creating and not self.user:

            password = generate_temp_password()

            user = User.objects.create_user(
                username=self.admission_number,
                password=password,
                first_name=self.first_name,
                last_name=self.last_name,
            )

            self.user = user
            self.temporary_password = password

            super().save(
                update_fields=[
                    "user",
                    "temporary_password",
                ]
            )

    def __str__(self):
        return f"{self.admission_number} - {self.first_name} {self.last_name}"


# =====================================
# GUARDIAN
# =====================================

class Guardian(models.Model):

    RELATIONSHIP_CHOICES = (
        ("Father", "Father"),
        ("Mother", "Mother"),
        ("Guardian", "Guardian"),
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="guardians"
    )

    full_name = models.CharField(max_length=150)

    relationship = models.CharField(
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )

    phone_number = models.CharField(max_length=20)

    alternative_phone = models.CharField(
        max_length=20,
        blank=True
    )

    email = models.EmailField(blank=True)

    national_id = models.CharField(
        max_length=30,
        blank=True
    )

    occupation = models.CharField(
        max_length=100,
        blank=True
    )

    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.full_name} ({self.student.admission_number})"