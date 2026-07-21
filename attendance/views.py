from datetime import date
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from django.conf import settings
import os
from core.models import SchoolSettings
# from core.models import School
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from classes.models import ClassRoom
from students.models import Student
from django.db.models import Count, Q
from .models import AttendanceRegister, StudentAttendance

from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font

@login_required
def attendance_home(request):

    classes = (
        ClassRoom.objects
        .select_related(
            "class_level",
            "stream",
        )
        .order_by(
            "class_level__order",
            "stream__name",
        )
    )

    return render(
        request,
        "attendance/home.html",
        {
            "classes": classes,
        },
    )


@login_required
def mark_attendance(request, class_id):

    classroom = get_object_or_404(
        ClassRoom,
        id=class_id,
    )

    students = (
        Student.objects
        .filter(
            classroom=classroom,
        )
        .order_by(
            "first_name",
            "last_name",
        )
    )

    register, created = AttendanceRegister.objects.get_or_create(
        classroom=classroom,
        attendance_date=date.today(),
        defaults={
            "created_by": request.user,
        },
    )

    attendance = {}

    for record in register.records.select_related("student"):
        attendance[record.student_id] = record.status

    context = {
        "classroom": classroom,
        "students": students,
        "register": register,
        "attendance": attendance,
        "today": date.today(),
    }

    return render(
        request,
        "attendance/mark_attendance.html",
        context,
    )


@login_required
def save_attendance(request, class_id):

    classroom = get_object_or_404(
        ClassRoom,
        id=class_id,
    )

    register, created = AttendanceRegister.objects.get_or_create(
        classroom=classroom,
        attendance_date=date.today(),
        defaults={
            "created_by": request.user,
        },
    )

    if request.method == "POST":

        students = Student.objects.filter(
            classroom=classroom
        )

        for student in students:

            status = request.POST.get(
                f"student_{student.id}",
                "Present",
            )

            StudentAttendance.objects.update_or_create(
                register=register,
                student=student,
                defaults={
                    "status": status,
                },
            )

        messages.success(
            request,
            "Attendance saved successfully.",
        )

        return redirect(
            "attendance:mark_attendance",
            class_id=classroom.id,
        )

    return redirect(
        "attendance:attendance_home"
    )


@login_required
def attendance_history(request):

    registers = (
        AttendanceRegister.objects
        .select_related("classroom")
        .prefetch_related("records")
        .order_by("-attendance_date")
    )

    context = {
        "registers": registers,
    }

    return render(
        request,
        "attendance/history.html",
        context,
    )

@login_required
def view_register(request, register_id):

    register = get_object_or_404(
        AttendanceRegister,
        id=register_id,
    )

    records = StudentAttendance.objects.filter(
        register=register
    ).select_related("student")

    if request.method == "POST":

        for record in records:

            status = request.POST.get(
                f"student_{record.student.id}"
            )

            record.status = status
            record.save()

        messages.success(
            request,
            "Attendance updated successfully."
        )

        return redirect(
            "attendance:view_register",
            register.id,
        )

    return render(
        request,
        "attendance/view_register.html",
        {
            "register": register,
            "records": records,
        },
    )

@login_required
def attendance_history(request):

    registers = (
        AttendanceRegister.objects
        .select_related("classroom")
        .prefetch_related("records")
        .order_by("-attendance_date")
    )

    classroom = request.GET.get("class")
    date = request.GET.get("date")

    if classroom:
        registers = registers.filter(classroom_id=classroom)

    if date:
        registers = registers.filter(attendance_date=date)

    total_registers = registers.count()

    total_present = StudentAttendance.objects.filter(
        status="Present"
    ).count()

    total_absent = StudentAttendance.objects.filter(
        status="Absent"
    ).count()

    total_late = StudentAttendance.objects.filter(
        status="Late"
    ).count()

    total_excused = StudentAttendance.objects.filter(
        status="Excused"
    ).count()

    context = {
        "registers": registers,
        "classes": ClassRoom.objects.all(),
        "total_registers": total_registers,
        "total_present": total_present,
        "total_absent": total_absent,
        "total_late": total_late,
        "total_excused": total_excused,
    }

    return render(
        request,
        "attendance/history.html",
        context,
    )



@login_required
def export_excel(request, register_id):

    register = get_object_or_404(
        AttendanceRegister,
        id=register_id,
    )

    records = StudentAttendance.objects.filter(
        register=register
    ).select_related("student")

    workbook = Workbook()

    worksheet = workbook.active

    worksheet.title = "Attendance"

    worksheet["A1"] = "Attendance Register"
    worksheet["A1"].font = Font(bold=True, size=16)

    worksheet["A2"] = f"Class: {register.classroom}"
    worksheet["A3"] = f"Date: {register.attendance_date}"

    worksheet.append([])

    worksheet.append([
        "#",
        "Admission Number",
        "Student Name",
        "Status",
    ])

    row = 6

    for index, record in enumerate(records, start=1):

        worksheet.cell(row=row, column=1).value = index

        worksheet.cell(row=row, column=2).value = (
            record.student.admission_number
        )

        worksheet.cell(row=row, column=3).value = (
            f"{record.student.first_name} "
            f"{record.student.last_name}"
        )

        worksheet.cell(row=row, column=4).value = record.status

        row += 1

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response[
        "Content-Disposition"
    ] = (
        f'attachment; filename="Attendance_{register.classroom}_{register.attendance_date}.xlsx"'
    )

    workbook.save(response)

    return response


@login_required
def export_pdf(request, register_id):
    return HttpResponse("PDF export is under development.")


@login_required
def export_pdf(request, register_id):

    register = get_object_or_404(
        AttendanceRegister,
        id=register_id,
    )

    records = (
        StudentAttendance.objects
        .filter(register=register)
        .select_related("student")
        .order_by(
            "student__first_name",
            "student__last_name",
        )
    )

    school = SchoolSettings.objects.first()

    present = records.filter(status="Present").count()
    absent = records.filter(status="Absent").count()
    late = records.filter(status="Late").count()
    excused = records.filter(status="Excused").count()

    school_logo = None

    if school and school.logo:
        school_logo = "file://" + school.logo.path

    context = {

        "school": school,

        "register": register,

        "records": records,

        "school_logo": school_logo,

        "present": present,

        "absent": absent,

        "late": late,

        "excused": excused,

        "total": records.count(),

    }

    html = render_to_string(
        "attendance/pdf_register.html",
        context,
    )

    pdf = HTML(
        string=html,
        base_url=request.build_absolute_uri("/")
    ).write_pdf()

    filename = (
        f"Attendance_{register.classroom}_{register.attendance_date}.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'attachment; filename="{filename}"'
    )

    return response


from django.db.models import Count, Q
from datetime import date

@login_required
def attendance_dashboard(request):

    today = date.today()

    today_registers = AttendanceRegister.objects.filter(
        attendance_date=today
    )

    today_records = StudentAttendance.objects.filter(
        register__attendance_date=today
    )

    total_students = Student.objects.count()

    present = today_records.filter(status="Present").count()

    absent = today_records.filter(status="Absent").count()

    late = today_records.filter(status="Late").count()

    excused = today_records.filter(status="Excused").count()

    percentage = 0

    if total_students > 0:
        percentage = round((present / total_students) * 100)

    classes = (
        AttendanceRegister.objects
        .values("classroom__class_level__name", "classroom__stream__name")
        .annotate(total=Count("records"))
        .order_by("classroom__class_level__order")
    )

    context = {

        "today": today,

        "total_students": total_students,

        "present": present,

        "absent": absent,

        "late": late,

        "excused": excused,

        "percentage": percentage,

        "classes": classes,

    }

    return render(
        request,
        "attendance/dashboard.html",
        context,
    )
