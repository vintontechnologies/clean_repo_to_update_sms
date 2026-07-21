from django.contrib import admin

from .models import (
    ExamType,
    Exam,
    ExamResult,
)


# ======================================
# EXAM TYPE
# ======================================

@admin.register(ExamType)
class ExamTypeAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "code",
        "weight",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "code",
    )

    ordering = (
        "name",
    )


# ======================================
# EXAM
# ======================================

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):

    list_display = (
        "exam_name",
        "exam_type",
        "academic_year",
        "academic_term",
        "classroom",
        "subject",
        "exam_date",
        "total_marks",
        "is_published",
    )

    list_filter = (
        "academic_year",
        "academic_term",
        "exam_type",
        "classroom",
        "subject",
        "is_published",
    )

    search_fields = (
        "exam_name",
        "subject__name",
        "subject__code",
        "classroom__class_level__name",
        "classroom__stream__name",
    )

    autocomplete_fields = (
        "academic_year",
        "academic_term",
        "classroom",
        "subject",
        "exam_type",
    )

    ordering = (
        "-exam_date",
        "classroom",
        "subject",
    )


# ======================================
# EXAM RESULTS
# ======================================

@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "exam",
        "teacher",
        "marks",
        "grade",
        "remarks",
    )

    list_editable = (
        "marks",
    )

    readonly_fields = (
        "grade",
        "remarks",
        "entered_at",
        "updated_at",
    )

    list_filter = (
        "exam",
        "teacher",
    )

    search_fields = (
        "student__admission_number",
        "student__first_name",
        "student__last_name",
        "exam__subject__name",
        "exam__exam_name",
    )

    autocomplete_fields = (
        "student",
        "exam",
        "teacher",
    )

    ordering = (
        "student",
        "exam",
    )

from .models import (
    ExamType,
    Exam,
    ExamResult,
    StudentResultSummary,
)

@admin.register(StudentResultSummary)
class StudentResultSummaryAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "exam",
        "total_marks",
        "average_marks",
        "grade",
        "position",
        "subjects_done",
        "promoted",
    )

    list_filter = (
        "exam",
        "grade",
        "promoted",
    )

    search_fields = (
        "student__admission_number",
        "student__first_name",
        "student__last_name",
    )

    autocomplete_fields = (
        "student",
        "exam",
    )

    readonly_fields = (
        "total_marks",
        "average_marks",
        "grade",
        "position",
        "subjects_done",
    )

    ordering = (
        "position",
        "-average_marks",
    )