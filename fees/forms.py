from django import forms

from .models import (
    FeeCategory,
    FeeStructure,
    FeePayment,
)


class FeeCategoryForm(forms.ModelForm):

    class Meta:
        model = FeeCategory
        fields = ["name"]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Fee Category",
                }
            ),
        }


class FeeStructureForm(forms.ModelForm):

    class Meta:
        model = FeeStructure
        fields = [
            "academic_year",
            "term",
            "classroom",
            "category",
            "amount",
        ]

        widgets = {
            "academic_year": forms.Select(
                attrs={"class": "form-select"}
            ),
            "term": forms.Select(
                attrs={"class": "form-select"}
            ),
            "classroom": forms.Select(
                attrs={"class": "form-select"}
            ),
            "category": forms.Select(
                attrs={"class": "form-select"}
            ),
            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                }
            ),
        }


class FeePaymentForm(forms.ModelForm):

    class Meta:
        model = FeePayment
        exclude = (
            "receipt_number",
            "received_by",
            "payment_date",
        )

        widgets = {
            "student_fee": forms.Select(
                attrs={"class": "form-select"}
            ),
            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                }
            ),
            "payment_method": forms.Select(
                attrs={"class": "form-select"}
            ),
            "transaction_code": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "paid_by": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }