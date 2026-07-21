from django.contrib import admin

from .models import (
    Subject,
    ClassSubject,
)


# =====================================
# SUBJECT ADMIN
# =====================================

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):

    list_display = (
        "code",
        "name",
        "short_name",
        "pass_mark",
        "total_marks",
        "is_compulsory",
        "is_active",
    )

    list_filter = (
        "is_compulsory",
        "is_active",
    )

    search_fields = (
        "code",
        "name",
        "short_name",
    )

    ordering = (
        "name",
    )


# =====================================
# CLASS SUBJECT ADMIN
# =====================================

@admin.register(ClassSubject)
class ClassSubjectAdmin(admin.ModelAdmin):

    list_display = (
        "classroom",
        "subject",
        "academic_year",
        "academic_term",
        "is_examined",
        "is_active",
    )

    list_filter = (
        "academic_year",
        "academic_term",
        "classroom",
        "subject",
        "is_examined",
        "is_active",
    )

    search_fields = (
        "subject__code",
        "subject__name",
        "classroom__class_level__name",
        "classroom__stream__name",
        "academic_year__name",
        "academic_term__name",
    )

    ordering = (
        "academic_year",
        "academic_term",
        "classroom",
        "subject",
    )