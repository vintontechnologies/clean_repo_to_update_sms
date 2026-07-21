from django.contrib import admin
from django.http import HttpResponse

from openpyxl import Workbook
from reportlab.pdfgen import canvas
from django.contrib import admin

admin.site.site_header = "Matanomane Admin"
admin.site.site_title = "Matanomane Admin Portal"
admin.site.index_title = "Matanomane School Management System"
import csv

from .models import (
    Student,
    Guardian,
    AdmissionCounter,
)


# =====================================
# GUARDIAN INLINE
# =====================================

class GuardianInline(admin.TabularInline):
    model = Guardian
    extra = 1


# =====================================
# ADMISSION COUNTER
# =====================================

@admin.register(AdmissionCounter)
class AdmissionCounterAdmin(admin.ModelAdmin):

    list_display = (
        "class_level",
        "year",
        "last_number",
    )

    list_filter = (
        "year",
        "class_level",
    )

    search_fields = (
        "class_level__name",
        "class_level__code",
    )


# =====================================
# STUDENT ADMIN
# =====================================

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    inlines = [GuardianInline]

    list_display = (
        "admission_number",
        "first_name",
        "last_name",
        "classroom",
        "status",
        "username",
        "temporary_password",
    )

    search_fields = (
        "admission_number",
        "first_name",
        "last_name",
        "user__username",
    )

    list_filter = (
        "classroom",
        "status",
        "gender",
        "is_password_changed",
    )

    readonly_fields = (
        "admission_number",
        "temporary_password",
        "user",
    )

    fieldsets = (

        ("Student Information", {
            "fields": (
                "admission_number",
                "user",
                "temporary_password",
                "first_name",
                "middle_name",
                "last_name",
                "gender",
                "date_of_birth",
                "passport",
            )
        }),

        ("Academic Information", {
            "fields": (
                "classroom",
                "admission_date",
                "status",
                "is_password_changed",
            )
        }),

    )

    actions = [
        "export_students_csv",
        "export_students_excel",
        "export_students_pdf",
    ]

    # =====================================

    def username(self, obj):
        if obj.user:
            return obj.user.username
        return "-"

    username.short_description = "Username"

    # =====================================
    # CSV
    # =====================================

    def export_students_csv(self, request, queryset):

        response = HttpResponse(content_type="text/csv")

        response["Content-Disposition"] = (
            'attachment; filename="students.csv"'
        )

        writer = csv.writer(response)

        writer.writerow([
            "Admission",
            "First Name",
            "Last Name",
            "Class",
            "Username",
            "Password",
        ])

        for student in queryset:

            writer.writerow([
                student.admission_number,
                student.first_name,
                student.last_name,
                student.classroom,
                student.user.username if student.user else "",
                student.temporary_password,
            ])

        return response

    export_students_csv.short_description = (
        "Export Student Login CSV"
    )

    # =====================================
    # EXCEL
    # =====================================

    def export_students_excel(self, request, queryset):

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Students"

        sheet.append([
            "Admission",
            "First Name",
            "Last Name",
            "Class",
            "Username",
            "Password",
        ])

        for student in queryset:

            sheet.append([
                student.admission_number,
                student.first_name,
                student.last_name,
                str(student.classroom),
                student.user.username if student.user else "",
                student.temporary_password,
            ])

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        response["Content-Disposition"] = (
            'attachment; filename="students.xlsx"'
        )

        workbook.save(response)

        return response

    export_students_excel.short_description = (
        "Export Student Login Excel"
    )

    # =====================================
    # PDF
    # =====================================

    def export_students_pdf(self, request, queryset):

        response = HttpResponse(
            content_type="application/pdf"
        )

        response["Content-Disposition"] = (
            'attachment; filename="students.pdf"'
        )

        pdf = canvas.Canvas(response)

        pdf.drawString(
            50,
            800,
            "Matanomane Academy Student Login Details"
        )

        y = 770

        for student in queryset:

            pdf.drawString(
                40,
                y,
                f"{student.admission_number} | "
                f"{student.first_name} {student.last_name} | "
                f"{student.classroom} | "
                f"{student.user.username if student.user else ''} | "
                f"{student.temporary_password}"
            )

            y -= 20

            if y < 50:
                pdf.showPage()
                y = 800

        pdf.save()

        return response

    export_students_pdf.short_description = (
        "Export Student Login PDF"
    )