from django.contrib import admin

from .models import (
    AttendanceRegister,
    StudentAttendance,
)


class StudentAttendanceInline(admin.TabularInline):
    model = StudentAttendance
    extra = 0


@admin.register(AttendanceRegister)
class AttendanceRegisterAdmin(admin.ModelAdmin):

    list_display = (
        "classroom",
        "attendance_date",
        "session",
        "created_by",
    )

    list_filter = (
        "attendance_date",
        "session",
        "classroom",
    )

    search_fields = (
        "classroom__name",
    )

    date_hierarchy = "attendance_date"

    inlines = [
        StudentAttendanceInline,
    ]


@admin.register(StudentAttendance)
class StudentAttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "register",
        "status",
    )

    list_filter = (
        "status",
        "register__attendance_date",
    )

    search_fields = (
        "student__admission_number",
        "student__first_name",
        "student__last_name",
    )