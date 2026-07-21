from django import forms

from classes.models import (
    AcademicYear,
    AcademicTerm,
    ClassRoom,
)

from subjects.models import Subject


class AttendanceFilterForm(forms.Form):

    academic_year = forms.ModelChoiceField(
        queryset=AcademicYear.objects.all(),
        label="Academic Year",
    )

    academic_term = forms.ModelChoiceField(
        queryset=AcademicTerm.objects.all(),
        label="Academic Term",
    )

    classroom = forms.ModelChoiceField(
        queryset=ClassRoom.objects.all(),
        label="Class",
    )

    subject = forms.ModelChoiceField(
        queryset=Subject.objects.all(),
        label="Subject",
    )

    date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control",
            }
        )
    )