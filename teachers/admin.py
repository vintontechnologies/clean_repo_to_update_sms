from django.contrib import admin
from .models import Teacher, TeacherAllocation


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):

    list_display = (
        "employee_number",
        "first_name",
        "last_name",
        "email",
        "phone_number",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "employee_number",
        "first_name",
        "last_name",
        "email",
    )


@admin.register(TeacherAllocation)
class TeacherAllocationAdmin(admin.ModelAdmin):

    list_display = (
        "teacher",
        "academic_year",
        "academic_term",
        "classroom",
        "subject",
    )

    list_filter = (
        "academic_year",
        "academic_term",
        "classroom",
    )

    search_fields = (
        "teacher__first_name",
        "teacher__last_name",
        "subject__name",
    )