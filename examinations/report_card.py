from io import BytesIO

from django.http import HttpResponse

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from .models import (
    Exam,
    ExamResult,
    StudentResultSummary,
)


def generate_student_report(student, exam):
    """
    Generate a PDF report card for one student and one exam.
    """

    response = HttpResponse(
        content_type="application/pdf"
    )

    response[
        "Content-Disposition"
    ] = (
        f'attachment; filename="{student.admission_number}_report_card.pdf"'
    )

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=(8.27 * inch, 11.69 * inch),  # A4
        leftMargin=20,
        rightMargin=20,
        topMargin=20,
        bottomMargin=20,
    )

    styles = getSampleStyleSheet()

    story = []

    # ===================================================
    # SCHOOL TITLE
    # ===================================================

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    heading_style = styles["Heading2"]
    heading_style.alignment = TA_CENTER

    story.append(
        Paragraph(
            "<b>MATANOMANE ACADEMY</b>",
            title_style,
        )
    )

    story.append(
        Paragraph(
            "PRIMARY & JUNIOR SCHOOL",
            heading_style,
        )
    )

    story.append(
        Paragraph(
            "<b>STUDENT REPORT CARD</b>",
            heading_style,
        )
    )

    story.append(Spacer(1, 0.3 * inch))

    # ===================================================
    # STUDENT DETAILS
    # ===================================================

    details = [

        ["Admission No", student.admission_number],

        [
            "Student Name",
            f"{student.first_name} {student.last_name}",
        ],

        [
            "Class",
            str(exam.classroom),
        ],

        [
            "Academic Year",
            str(exam.academic_year),
        ],

        [
            "Academic Term",
            str(exam.academic_term),
        ],

        [
            "Exam",
            exam.exam_name,
        ],

        [
            "Exam Type",
            str(exam.exam_type),
        ],

    ]

    details_table = Table(
        details,
        colWidths=[140, 320],
    )

    details_table.setStyle(

        TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),

            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

        ])

    )

    story.append(details_table)

    story.append(Spacer(1, 0.35 * inch))

    # ===================================================
    # SUBJECT RESULTS
    # ===================================================

    results = ExamResult.objects.filter(
        student=student,
        exam=exam,
    ).select_related(
        "exam__subject"
    )

    subject_data = [

        [
            "Subject",
            "Marks",
            "Grade",
            "Remarks",
        ]

    ]

    total_marks = 0

    subject_count = 0

    for result in results:

        subject_data.append([

            result.exam.subject.name,

            f"{result.marks}",

            result.grade,

            result.remarks,

        ])

        total_marks += float(result.marks)

        subject_count += 1

    marks_table = Table(
        subject_data,
        colWidths=[220, 70, 70, 140],
    )

    marks_table.setStyle(

        TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),

            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EDF7")),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("ALIGN", (1, 1), (-1, -1), "CENTER"),

            ("BOTTOMPADDING", (0, 0), (-1, 0), 10),

        ])

    )

    story.append(marks_table)

    story.append(Spacer(1, 0.35 * inch))

    # ===================================================
    # SUMMARY
    # ===================================================

    summary = StudentResultSummary.objects.filter(
        student=student,
        exam=exam,
    ).first()

    if summary:

        summary_data = [

            ["Total Marks", summary.total_marks],

            ["Average", summary.average_marks],

            ["Overall Grade", summary.overall_grade],

            ["Position", summary.position],

            ["Teacher's Remarks", summary.remarks],

        ]

    else:

        average = (
            round(total_marks / subject_count, 2)
            if subject_count
            else 0
        )

        summary_data = [

            ["Total Marks", total_marks],

            ["Average", average],

            ["Overall Grade", "-"],

            ["Position", "-"],

            ["Teacher's Remarks", "-"],

        ]

    summary_table = Table(
        summary_data,
        colWidths=[180, 280],
    )

    summary_table.setStyle(

        TableStyle([

            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),

            ("BACKGROUND", (0, 0), (0, -1), colors.beige),

            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

        ])

    )

    story.append(summary_table)

    story.append(Spacer(1, 0.5 * inch))

    # ===================================================
    # SIGNATURES
    # ===================================================

    signatures = Table(

        [

            [

                "____________________",

                "____________________",

            ],

            [

                "Class Teacher",

                "Principal",

            ],

        ],

        colWidths=[220, 220],

    )

    signatures.setStyle(

        TableStyle([

            ("ALIGN", (0, 0), (-1, -1), "CENTER"),

            ("TOPPADDING", (0, 0), (-1, -1), 15),

        ])

    )

    story.append(signatures)

    story.append(Spacer(1, 0.4 * inch))

    # ===================================================
    # FOOTER
    # ===================================================

    footer = Paragraph(

        "<font size='9'>This is a computer generated report card.</font>",

        styles["Normal"],

    )

    story.append(footer)

    # ===================================================
    # BUILD PDF
    # ===================================================

    doc.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    response.write(pdf)

    return response