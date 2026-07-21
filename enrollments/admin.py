from django.contrib import admin

from .models import StudentEnrollment


@admin.register(StudentEnrollment)
class StudentEnrollmentAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "classroom",
        "academic_year",
        "academic_term",
        "is_active",
    )

    list_filter = (
        "academic_year",
        "academic_term",
        "classroom",
        "is_active",
    )

    search_fields = (
        "student__admission_number",
        "student__first_name",
        "student__last_name",
    )