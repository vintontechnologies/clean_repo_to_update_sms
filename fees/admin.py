from django.contrib import admin
from .models import (
    FeeCategory,
    FeeStructure,
    StudentFee,
    FeePayment,
)


@admin.register(FeeCategory)
class FeeCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = (
        "classroom",
        "academic_year",
        "term",
        "category",
        "amount",
    )

    list_filter = (
        "academic_year",
        "term",
        "classroom",
    )


@admin.register(StudentFee)
class StudentFeeAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "academic_year",
        "term",
        "total_fee",
        "amount_paid",
        "balance",
        "status",
    )

    list_filter = (
        "academic_year",
        "term",
        "status",
    )


@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = (
        "receipt_number",
        "student_fee",
        "amount",
        "payment_method",
        "payment_date",
    )

    list_filter = (
        "payment_method",
        "payment_date",
    )