from django.shortcuts import render, get_object_or_404

from students.models import Student
from examinations.models import (
    Exam,
    ExamResult,
    StudentResultSummary,
)


def report_card(request, student_id, exam_id):

    student = get_object_or_404(
        Student,
        pk=student_id,
    )

    exam = get_object_or_404(
        Exam,
        pk=exam_id,
    )

    results = (
        ExamResult.objects
        .filter(
            student=student,
            exam=exam,
        )
        .select_related("exam__subject")
        .order_by("exam__subject__name")
    )

    summary = get_object_or_404(
        StudentResultSummary,
        student=student,
        exam=exam,
    )

    context = {
        "student": student,
        "exam": exam,
        "results": results,
        "summary": summary,
    }

    return render(
        request,
        "reports/report_card.html",
        context,
    )