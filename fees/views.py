from .forms import (
    FeePaymentForm,
    FeeCategoryForm,
    FeeStructureForm,
)

from .forms import FeeStructureForm

from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from core.models import SchoolSettings
from decimal import Decimal
from django.db import transaction
from classes.models import AcademicYear, AcademicTerm, ClassRoom
from .models import FeeStructure, StudentFee
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Q
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum
from django.contrib import messages
from django.shortcuts import redirect

from .models import StudentFee, FeeStructure
from students.models import Student

from classes.models import ClassRoom
from .forms import FeePaymentForm
from .models import StudentFee, FeePayment,FeeCategory


@login_required
def dashboard(request):
    fees = StudentFee.objects.all()

    total_students = fees.count()

    total_expected = fees.aggregate(
        total=Sum("total_fee")
    )["total"] or 0

    total_paid = fees.aggregate(
        total=Sum("amount_paid")
    )["total"] or 0

    total_balance = fees.aggregate(
        total=Sum("balance")
    )["total"] or 0

    paid_students = fees.filter(status="Paid").count()
    partial_students = fees.filter(status="Partial").count()
    pending_students = fees.filter(status="Pending").count()

    recent_payments = (
        FeePayment.objects
        .select_related(
            "student_fee",
            "student_fee__student",
            "received_by",
        )
        .order_by("-payment_date")[:10]
    )

    collection_percentage = 0

    if total_expected:
        collection_percentage = round(
            (total_paid / total_expected) * 100,
            1,
        )

    context = {
        "total_students": total_students,
        "total_expected": total_expected,
        "total_paid": total_paid,
        "total_balance": total_balance,
        "paid_students": paid_students,
        "partial_students": partial_students,
        "pending_students": pending_students,
        "recent_payments": recent_payments,
        "collection_percentage": collection_percentage,
    }

    return render(request, "fees/dashboard.html", context)


@login_required
def student_fee_list(request):

    fees = (
        StudentFee.objects
        .select_related(
            "student",
            "student__classroom",
            "academic_year",
            "term",
        )
        .order_by("student__admission_number")
    )

    search = request.GET.get("search")
    status = request.GET.get("status")
    classroom = request.GET.get("class")

    if search:
        fees = fees.filter(
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search) |
            Q(student__admission_number__icontains=search)
        )

    if status:
        fees = fees.filter(status=status)

    if classroom:
        fees = fees.filter(student__classroom_id=classroom)

    return render(
        request,
        "fees/student_fee_list.html",
        {
            "fees": fees,
            "classes": ClassRoom.objects.all(),
            "search": search,
            "status": status,
            "selected_class": classroom,
        },
    )


@login_required
def student_fee_detail(request, pk):

    fee = get_object_or_404(
        StudentFee.objects.select_related(
            "student",
            "academic_year",
            "term",
        ),
        pk=pk,
    )

    payments = (
        fee.payments
        .select_related("received_by")
        .order_by("-payment_date")
    )

    total_payments = (
        payments.aggregate(total=Sum("amount"))["total"] or 0
    )

    return render(
        request,
        "fees/student_fee_detail.html",
        {
            "fee": fee,
            "payments": payments,
            "total_payments": total_payments,
        },
    )


# @login_required
# def payment_list(request):

#     payments = (
#         FeePayment.objects
#         .select_related(
#             "student_fee",
#             "student_fee__student",
#             "received_by",
#         )
#         .order_by("-payment_date")
#     )

#     search = request.GET.get("search")

#     if search:
#         payments = payments.filter(
#             Q(student_fee__student__admission_number__icontains=search) |
#             Q(student_fee__student__first_name__icontains=search) |
#             Q(student_fee__student__last_name__icontains=search)
#         )

#     return render(
#         request,
#         "fees/payment_list.html",
#         {
#             "payments": payments,
#             "search": search,
#         },
#     )


@login_required
def add_payment(request):

    if request.method == "POST":

        form = FeePaymentForm(request.POST)

        if form.is_valid():

            payment = form.save(commit=False)
            payment.received_by = request.user
            payment.save()

            messages.success(
                request,
                "Payment recorded successfully."
            )

            return redirect("fees:payments")

    else:
        form = FeePaymentForm()

    return render(
        request,
        "fees/add_payment.html",
        {
            "form": form,
        },
    )

@login_required
@transaction.atomic
def generate_fees(request):

    if request.method == "POST":

        year_id = request.POST.get("academic_year")
        term_id = request.POST.get("term")
        class_id = request.POST.get("classroom")

        academic_year = get_object_or_404(
            AcademicYear,
            pk=year_id,
        )

        term = get_object_or_404(
            AcademicTerm,
            pk=term_id,
        )

        classroom = get_object_or_404(
            ClassRoom,
            pk=class_id,
        )

        structures = FeeStructure.objects.filter(
            academic_year=academic_year,
            term=term,
            classroom=classroom,
        )

        if not structures.exists():

            messages.error(
                request,
                "No fee structure has been created for this class."
            )

            return redirect("fees:generate_fees")

        total_fee = structures.aggregate(
            total=Sum("amount")
        )["total"] or Decimal("0.00")

        students = classroom.student_set.all()

        created = 0

        for student in students:

            _, was_created = StudentFee.objects.get_or_create(
                student=student,
                academic_year=academic_year,
                term=term,
                defaults={
                    "total_fee": total_fee,
                },
            )

            if was_created:
                created += 1

        messages.success(
            request,
            f"{created} fee records generated successfully."
        )

        return redirect("fees:dashboard")

    context = {
        "years": AcademicYear.objects.all(),
        "terms": AcademicTerm.objects.all(),
        "classes": ClassRoom.objects.all(),
    }

    return render(
        request,
        "fees/generate_fees.html",
        context,
    )




@login_required
def fee_statement_pdf(request, pk):

    fee = get_object_or_404(
        StudentFee.objects.select_related(
            "student",
            "student__classroom",
            "academic_year",
            "term",
        ),
        pk=pk,
    )

    payments = fee.payments.select_related(
        "received_by"
    ).order_by("payment_date")

    school = SchoolSettings.objects.first()

    logo = None

    if school and school.logo:
        logo = "file://" + school.logo.path

    html = render_to_string(
        "fees/pdf_statement.html",
        {
            "school": school,
            "school_logo": logo,
            "fee": fee,
            "payments": payments,
        },
    )

    pdf = HTML(
        string=html,
        base_url=request.build_absolute_uri("/")
    ).write_pdf()

    filename = (
        f"{fee.student.admission_number}_Fee_Statement.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'attachment; filename="{filename}"'
    )

    return response




@login_required
def generate_fees(request):

    students = Student.objects.filter(status="Active")

    generated = 0

    for student in students:

        classroom = student.classroom

        fee_structures = FeeStructure.objects.filter(
            classroom=classroom
        )

        if not fee_structures.exists():
            continue

        academic_year = fee_structures.first().academic_year
        term = fee_structures.first().term

        total_fee = sum(
            (
                structure.amount
                for structure in fee_structures
            ),
            Decimal("0.00"),
        )

        StudentFee.objects.get_or_create(
            student=student,
            academic_year=academic_year,
            term=term,
            defaults={
                "total_fee": total_fee,
            },
        )

        generated += 1

    messages.success(
        request,
        f"{generated} student fee records generated successfully."
    )

    return redirect("fees:dashboard")


@login_required
def payment_receipt(request, pk):

    payment = get_object_or_404(
        FeePayment.objects.select_related(
            "student_fee__student",
            "student_fee__academic_year",
            "student_fee__term",
            "received_by",
        ),
        pk=pk,
    )

    return render(
        request,
        "fees/receipt.html",
        {
            "payment": payment,
        },
    )


@login_required
def payment_list(request):

    payments = (
        FeePayment.objects
        .select_related("student_fee__student")
        .order_by("-payment_date")
    )

    search = request.GET.get("search")

    if search:
        payments = payments.filter(
            student_fee__student__admission_number__icontains=search
        )

    return render(
        request,
        "fees/payment_list.html",
        {
            "payments": payments,
            "search": search,
        },
    )



@login_required
def category_list(request):

    categories = FeeCategory.objects.all()

    return render(
        request,
        "fees/category_list.html",
        {
            "categories": categories,
        },
    )


@login_required
def add_category(request):

    if request.method == "POST":

        form = FeeCategoryForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Category added successfully.",
            )

            return redirect("fees:categories")

    else:

        form = FeeCategoryForm()

    return render(
        request,
        "fees/add_category.html",
        {
            "form": form,
        },
    )


@login_required
def structure_list(request):

    structures = (
        FeeStructure.objects
        .select_related(
            "academic_year",
            "term",
            "classroom",
            "category",
        )
    )

    return render(
        request,
        "fees/structure_list.html",
        {
            "structures": structures,
        },
    )


@login_required
def add_structure(request):

    if request.method == "POST":

        form = FeeStructureForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Fee structure added successfully."
            )

            return redirect("fees:structure_list")

    else:

        form = FeeStructureForm()

    return render(
        request,
        "fees/add_structure.html",
        {
            "form": form,
        },
    )



@login_required
def edit_structure(request, pk):

    structure = get_object_or_404(
        FeeStructure,
        pk=pk,
    )

    if request.method == "POST":

        form = FeeStructureForm(
            request.POST,
            instance=structure,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Fee structure updated successfully."
            )

            return redirect("fees:structure_list")

    else:

        form = FeeStructureForm(
            instance=structure,
        )

    return render(
        request,
        "fees/add_structure.html",
        {
            "form": form,
        },
    )


@login_required
def delete_structure(request, pk):

    structure = get_object_or_404(
        FeeStructure,
        pk=pk,
    )

    if request.method == "POST":

        structure.delete()

        messages.success(
            request,
            "Fee structure deleted successfully."
        )

        return redirect("fees:structure_list")

    return render(
        request,
        "fees/delete_structure.html",
        {
            "structure": structure,
        },
    )