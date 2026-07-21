from django import forms

from .models import (
    AcademicYear,
    AcademicTerm,
    ClassLevel,
    Stream,
    ClassRoom,
)


class AcademicYearForm(forms.ModelForm):
    class Meta:
        model = AcademicYear
        fields = "__all__"


class AcademicTermForm(forms.ModelForm):
    class Meta:
        model = AcademicTerm
        fields = "__all__"


class ClassLevelForm(forms.ModelForm):
    class Meta:
        model = ClassLevel
        fields = "__all__"


class StreamForm(forms.ModelForm):
    class Meta:
        model = Stream
        fields = "__all__"


class ClassRoomForm(forms.ModelForm):
    class Meta:
        model = ClassRoom
        fields = "__all__"