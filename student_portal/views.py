from fees.models import StudentFee
from fees.views import fee_statement_pdf

from django.db.models import Sum
from fees.models import StudentFee, FeePayment






from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from attendance.models import StudentAttendance

from django.contrib import messages
from django.contrib.auth import (
    authenticate,
    login,
    logout,
    update_session_auth_hash,
)

from django.http import HttpResponse
from django.template.loader import render_to_string

from weasyprint import HTML
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import render, redirect

from students.models import Student
from subjects.models import ClassSubject
from teachers.models import TeacherAllocation
from examinations.models import ExamResult
from examinations.models import ExamResult
from examinations.models import (
    ExamResult,
    StudentResultSummary,
    Exam,
)
# ==========================================
# STUDENT LOGIN
# ==========================================

def student_login(request):

    if request.user.is_authenticated:
        return redirect("student_portal:dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:

            login(request, user)

            try:
                if user.profile.must_change_password:
                    return redirect("student_portal:password_change")
            except Exception:
                pass

            return redirect("student_portal:dashboard")

        messages.error(
            request,
            "Invalid Admission Number or Password."
        )

    return render(
        request,
        "student_portal/login.html",
    )


# ==========================================
# DASHBOARD
# ==========================================

@login_required
def dashboard(request):

    try:
        student = Student.objects.select_related(
            "classroom"
        ).get(
            user=request.user
        )

    except Student.DoesNotExist:

        messages.error(
            request,
            "Student profile not found."
        )

        logout(request)

        return redirect("student_portal:login")

    total_subjects = ClassSubject.objects.filter(
        classroom=student.classroom,
        is_active=True,
    ).count()

    recent_results = (
        ExamResult.objects
        .filter(student=student)
        .select_related(
            "exam",
            "exam__subject",
        )
        .order_by("-entered_at")[:10]
    )

    average_marks = (
        ExamResult.objects
        .filter(student=student)
        .aggregate(avg=Avg("marks"))["avg"] or 0
    )

    context = {
        "student": student,
        "total_subjects": total_subjects,
        "recent_results": recent_results,
        "average_marks": round(average_marks, 2),
    }

    return render(
        request,
        "student_portal/dashboard.html",
        context,
    )



# ==========================================
# REPORT CARD
# ==========================================

@login_required
def report_card(request):

    try:

        student = Student.objects.select_related(
            "classroom"
        ).get(
            user=request.user
        )

    except Student.DoesNotExist:

        messages.error(
            request,
            "Student profile not found."
        )

        return redirect(
            "student_portal:dashboard"
        )

    summaries = (
        StudentResultSummary.objects
        .filter(
            student=student,
            exam__is_published=True,
        )
        .select_related(
            "exam",
            "exam__exam_type",
            "exam__academic_year",
            "exam__academic_term",
        )
        .order_by(
            "-exam__exam_date"
        )
    )

    context = {

        "student": student,

        "summaries": summaries,

    }

    return render(
        request,
        "student_portal/report_card.html",
        context,
    )


# ==========================================
# VIEW REPORT CARD
# ==========================================

@login_required
def view_report(request, summary_id):

    student = get_object_or_404(
        Student,
        user=request.user,
    )

    summary = get_object_or_404(
        StudentResultSummary,
        id=summary_id,
        student=student,
    )

    results = (
        ExamResult.objects
        .filter(
            student=student,
            exam=summary.exam,
        )
        .select_related(
            "exam__subject",
            "teacher",
        )
        .order_by(
            "exam__subject__name",
        )
    )

    context = {

        "student": student,

        "summary": summary,

        "results": results,

    }

    return render(
        request,
        "student_portal/view_report.html",
        context,
    )

# ==========================================
# MY RESULTS
# ==========================================

@login_required
def my_results(request):

    try:

        student = Student.objects.select_related(
            "classroom"
        ).get(
            user=request.user
        )

    except Student.DoesNotExist:

        messages.error(
            request,
            "Student profile not found."
        )

        return redirect(
            "student_portal:dashboard"
        )

    results = (
        ExamResult.objects
        .filter(
            student=student,
            exam__is_published=True,
        )
        .select_related(
            "exam",
            "exam__subject",
            "exam__exam_type",
            "exam__academic_year",
            "exam__academic_term",
            "teacher",
        )
        .order_by(
            "-exam__exam_date",
            "exam__subject__name",
        )
    )

    summaries = (
        StudentResultSummary.objects
        .filter(
            student=student,
            exam__is_published=True,
        )
        .select_related(
            "exam",
            "exam__exam_type",
        )
        .order_by(
            "-exam__exam_date",
        )
    )

    context = {

        "student": student,

        "results": results,

        "summaries": summaries,

    }

    return render(
        request,
        "student_portal/my_results.html",
        context,
    )

# # ==========================================
# # DOWNLOAD REPORT CARD
# # ==========================================

# @login_required
# def download_report(request, summary_id):

#     student = get_object_or_404(
#         Student,
#         user=request.user,
#     )

#     summary = get_object_or_404(
#         StudentResultSummary,
#         id=summary_id,
#         student=student,
#     )

#     results = (
#         ExamResult.objects
#         .filter(
#             student=student,
#             exam=summary.exam,
#         )
#         .select_related(
#             "exam__subject",
#             "teacher",
#         )
#         .order_by(
#             "exam__subject__name"
#         )
#     )

#     context = {
#         "student": student,
#         "summary": summary,
#         "results": results,
#     }

#     html = render_to_string(
#         "student_portal/report_card_pdf.html",
#         context,
#     )

#     pdf = HTML(
#         string=html,
#         base_url=request.build_absolute_uri("/")
#     ).write_pdf()

#     filename = (
#         f"{student.admission_number.replace('/', '_')}_ReportCard.pdf"
#     )

#     response = HttpResponse(
#         pdf,
#         content_type="application/pdf",
#     )

#     response[
#         "Content-Disposition"
#     ] = f'attachment; filename="{filename}"'

#     return response
# ==========================================
# MY SUBJECTS
# ==========================================


@login_required
def my_subjects(request):

    try:
        student = Student.objects.select_related(
            "classroom"
        ).get(
            user=request.user
        )

    except Student.DoesNotExist:

        messages.error(
            request,
            "Student profile not found."
        )

        return redirect(
            "student_portal:dashboard"
        )

    subjects = (
        ClassSubject.objects
        .filter(
            classroom=student.classroom,
            is_active=True,
        )
        .select_related(
            "subject",
            "classroom",
            "academic_year",
            "academic_term",
        )
        .order_by("subject__name")
    )

    # Attach allocated teacher to each subject
    for subject in subjects:

        allocation = (
            TeacherAllocation.objects
            .filter(
                classroom=subject.classroom,
                subject=subject.subject,
                academic_year=subject.academic_year,
                academic_term=subject.academic_term,
            )
            .select_related("teacher")
            .first()
        )

        subject.teacher = allocation.teacher if allocation else None

    context = {
        "student": student,
        "subjects": subjects,
    }

    return render(
        request,
        "student_portal/my_subjects.html",
        context,
    )


# ==========================================
# CHANGE PASSWORD
# ==========================================

@login_required
def password_change(request):

    if request.method == "POST":

        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:

            messages.error(
                request,
                "Passwords do not match."
            )

        else:

            request.user.set_password(password1)
            request.user.save()

            try:
                request.user.profile.must_change_password = False
                request.user.profile.save()
            except Exception:
                pass

            update_session_auth_hash(
                request,
                request.user,
            )

            messages.success(
                request,
                "Password changed successfully."
            )

            return redirect(
                "student_portal:dashboard"
            )

    return render(
        request,
        "student_portal/password_change.html",
    )


# ==========================================
# LOGOUT
# ==========================================

@login_required
def student_logout(request):

    logout(request)

    messages.success(
        request,
        "You have been logged out successfully."
    )

    return redirect(
        "student_portal:login"
    )



from pathlib import Path

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from django.contrib.auth.decorators import login_required

from weasyprint import HTML

from students.models import Student
from examinations.models import StudentResultSummary, ExamResult
from core.models import SchoolSettings


# ==========================================
# DOWNLOAD REPORT CARD
# ==========================================

@login_required
def download_report(request, summary_id):

    student = get_object_or_404(
        Student,
        user=request.user,
    )

    summary = get_object_or_404(
        StudentResultSummary,
        id=summary_id,
        student=student,
    )

    results = (
        ExamResult.objects
        .filter(
            student=student,
            exam=summary.exam,
        )
        .select_related(
            "exam__subject",
            "teacher",
        )
        .order_by(
            "exam__subject__name"
        )
    )

    # Load school information
    school = SchoolSettings.objects.first()

    school_logo = None
    student_photo = None

    # Convert logo path to file:// URI
    if school and school.logo:
        logo_path = Path(
            settings.MEDIA_ROOT
        ) / school.logo.name

        if logo_path.exists():
            school_logo = logo_path.resolve().as_uri()

    # Convert passport path to file:// URI
    if student.passport:
        passport_path = Path(
            settings.MEDIA_ROOT
        ) / student.passport.name

        if passport_path.exists():
            student_photo = passport_path.resolve().as_uri()

    context = {

        "school": school,

        "student": student,

        "summary": summary,

        "results": results,

        "school_logo": school_logo,

        "student_photo": student_photo,

    }

    html = render_to_string(
        "student_portal/report_card_pdf.html",
        context,
    )

    pdf = HTML(
        string=html,
        base_url=request.build_absolute_uri("/")
    ).write_pdf()

    filename = (
        f"{student.admission_number.replace('/', '_')}_Report_Card.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'attachment; filename="{filename}"'
    )

    return response

# ==========================================
# ATTENDANCE VIEW
# ==========================================




@login_required
def myattendance(request):

    student = request.user.student

    records = (
        StudentAttendance.objects
        .filter(student=student)
        .select_related(
            "register",
            "register__classroom",
        )
        .order_by("-register__attendance_date")
    )

    present = records.filter(status="Present").count()
    absent = records.filter(status="Absent").count()
    late = records.filter(status="Late").count()
    excused = records.filter(status="Excused").count()

    total = records.count()

    percentage = 0

    if total:
        percentage = round((present / total) * 100, 1)

    context = {

        "student": student,

        "records": records,

        "present": present,

        "absent": absent,

        "late": late,

        "excused": excused,

        "total": total,

        "percentage": percentage,

    }

    return render(
        request,
        "student_portal/attendance.html",
        context,
    )






@login_required
def my_fees(request):

    student = get_object_or_404(
        Student.objects.select_related("classroom"),
        user=request.user,
    )

    fees = (
        StudentFee.objects
        .filter(student=student)
        .select_related(
            "academic_year",
            "term",
        )
        .prefetch_related("payments")
        .order_by("-academic_year", "-term")
    )

    payments = (
        FeePayment.objects
        .filter(student_fee__student=student)
        .select_related(
            "student_fee",
        )
        .order_by("-payment_date")
    )

    summary = fees.aggregate(
        total_fee=Sum("total_fee"),
        total_paid=Sum("amount_paid"),
        total_balance=Sum("balance"),
    )

    context = {

        "student": student,

        "fees": fees,

        "payments": payments,

        "total_fee": summary["total_fee"] or 0,

        "total_paid": summary["total_paid"] or 0,

        "total_balance": summary["total_balance"] or 0,

    }

    return render(
        request,
        "student_portal/my_fees.html",
        context,
    )



@login_required
def fee_statement(request):

    student = get_object_or_404(
        Student,
        user=request.user,
    )

    fee = (
        StudentFee.objects
        .filter(student=student)
        .order_by("-academic_year", "-term")
        .first()
    )

    if not fee:

        messages.error(
            request,
            "No fee statement available."
        )

        return redirect(
            "student_portal:fees"
        )

    return fee_statement_pdf(
        request,
        fee.pk,
    )


from decimal import Decimal

@login_required
def student_ledger(request, pk):

    fee = get_object_or_404(
        StudentFee.objects.select_related(
            "student",
            "academic_year",
            "term",
        ),
        pk=pk,
    )

    ledger = []

    balance = fee.total_fee

    ledger.append(
        {
            "date": None,
            "description": "Fee Charged",
            "debit": fee.total_fee,
            "credit": Decimal("0.00"),
            "balance": balance,
        }
    )

    payments = (
        fee.payments
        .order_by("payment_date")
    )

    for payment in payments:

        balance -= payment.amount

        ledger.append(
            {
                "date": payment.payment_date,
                "description": (
                    f"{payment.payment_method} "
                    f"({payment.receipt_number})"
                ),
                "debit": Decimal("0.00"),
                "credit": payment.amount,
                "balance": balance,
            }
        )

    return render(
        request,
        "fees/student_ledger.html",
        {
            "fee": fee,
            "ledger": ledger,
        },
    )


from django.db.models import Avg, Sum
from decimal import Decimal

...

@login_required
def dashboard(request):

    try:
        student = Student.objects.select_related(
            "classroom"
        ).get(user=request.user)

    except Student.DoesNotExist:

        messages.error(
            request,
            "Student profile not found."
        )

        logout(request)

        return redirect("student_portal:login")

    total_subjects = ClassSubject.objects.filter(
        classroom=student.classroom,
        is_active=True,
    ).count()

    recent_results = (
        ExamResult.objects.filter(student=student)
        .select_related(
            "exam",
            "exam__subject",
        )
        .order_by("-entered_at")[:10]
    )

    average_marks = (
        ExamResult.objects.filter(student=student)
        .aggregate(avg=Avg("marks"))["avg"] or 0
    )

    fees = StudentFee.objects.filter(student=student)

    total_fee = fees.aggregate(
        total=Sum("total_fee")
    )["total"] or Decimal("0.00")

    total_paid = fees.aggregate(
        total=Sum("amount_paid")
    )["total"] or Decimal("0.00")

    total_balance = fees.aggregate(
        total=Sum("balance")
    )["total"] or Decimal("0.00")

    context = {
        "student": student,
        "total_subjects": total_subjects,
        "recent_results": recent_results,
        "average_marks": round(average_marks, 2),
        "total_fee": total_fee,
        "total_paid": total_paid,
        "total_balance": total_balance,
    }

    return render(
        request,
        "student_portal/dashboard.html",
        context,
    )


@login_required
def my_profile(request):
    student = Student.objects.select_related(
        "classroom"
    ).get(user=request.user)

    return render(
        request,
        "student_portal/profile.html",
        {
            "student": student,
        },
    )