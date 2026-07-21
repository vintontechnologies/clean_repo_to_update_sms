from django.shortcuts import render
from students.models import Student
from teachers.models import Teacher
from classes.models import ClassRoom
from subjects.models import Subject
from examinations.models import Exam
from fees.models import StudentFee

def dashboard(request):
    context = {
        "total_students": Student.objects.count(),
        "total_teachers": Teacher.objects.count(),
        "total_classes": ClassRoom.objects.count(),
        "total_subjects": Subject.objects.count(),
        "total_exams": Exam.objects.count(),
        "recent_students": Student.objects.order_by("-id")[:5],
        "recent_fees": StudentFee.objects.order_by("-id")[:5],
    }

    return render(
        request,
        "admin_dashboard/dashboard.html",
        context,
    )