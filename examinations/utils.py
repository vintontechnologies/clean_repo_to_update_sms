from django.db.models import Sum, Avg, Count

from .models import (
    Exam,
    ExamResult,
    StudentResultSummary,
)


# ==========================================
# OVERALL GRADE
# ==========================================

def overall_grade(average):

    if average >= 80:
        return "A"

    elif average >= 75:
        return "A-"

    elif average >= 70:
        return "B+"

    elif average >= 65:
        return "B"

    elif average >= 60:
        return "B-"

    elif average >= 55:
        return "C+"

    elif average >= 50:
        return "C"

    elif average >= 45:
        return "C-"

    elif average >= 40:
        return "D+"

    elif average >= 35:
        return "D"

    return "E"


# ==========================================
# TEACHER REMARKS
# ==========================================

def teacher_remark(average):

    if average >= 80:
        return "Excellent Performance"

    elif average >= 70:
        return "Very Good"

    elif average >= 60:
        return "Good Performance"

    elif average >= 50:
        return "Fair Performance"

    elif average >= 40:
        return "Needs Improvement"

    return "Work Harder"


# ==========================================
# PROMOTION
# ==========================================

def promoted(average):

    return average >= 40


# ==========================================
# CALCULATE SUMMARY
# ==========================================

def calculate_exam_summary(exam):

    students = (
        ExamResult.objects
        .filter(exam=exam)
        .values_list(
            "student",
            flat=True
        )
        .distinct()
    )

    for student in students:

        results = ExamResult.objects.filter(
            exam=exam,
            student_id=student
        )

        total_marks = (
            results.aggregate(
                total=Sum("marks")
            )["total"] or 0
        )

        average_marks = (
            results.aggregate(
                average=Avg("marks")
            )["average"] or 0
        )

        subjects_done = (
            results.aggregate(
                count=Count("id")
            )["count"] or 0
        )

        StudentResultSummary.objects.update_or_create(

            student_id=student,

            exam=exam,

            defaults={

                "total_marks": total_marks,

                "average_marks": average_marks,

                "subjects_done": subjects_done,

                "grade": overall_grade(average_marks),

                "teacher_remarks": teacher_remark(
                    average_marks
                ),

                "promoted": promoted(
                    average_marks
                ),
            }
        )

    update_positions(exam)


# ==========================================
# CLASS POSITIONS
# ==========================================

def update_positions(exam):

    summaries = (
        StudentResultSummary.objects
        .filter(exam=exam)
        .order_by(
            "-average_marks",
            "-total_marks"
        )
    )

    position = 1

    for summary in summaries:

        summary.position = position

        summary.save(
            update_fields=[
                "position"
            ]
        )

        position += 1


# ==========================================
# RECALCULATE ENTIRE EXAM
# ==========================================

def recalculate_exam(exam_id):

    try:

        exam = Exam.objects.get(
            id=exam_id
        )

        calculate_exam_summary(exam)

    except Exam.DoesNotExist:

        return