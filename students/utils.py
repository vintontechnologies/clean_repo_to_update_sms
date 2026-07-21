from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
import qrcode
import os


def generate_id_card(student):
    file_path = f"media/id_cards/{student.admission_number}.pdf"

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    c = canvas.Canvas(file_path, pagesize=A4)

    # HEADER
    c.setFont("Helvetica-Bold", 18)
    c.drawString(180, 800, "MATANOMANE ACADEMY")

    c.setFont("Helvetica", 14)
    c.drawString(220, 780, "STUDENT ID CARD")

    # DETAILS
    c.setFont("Helvetica", 12)
    c.drawString(100, 720, f"Name: {student.first_name} {student.last_name}")
    c.drawString(100, 700, f"Admission No: {student.admission_number}")
    c.drawString(100, 680, f"Course: {student.course.name}")
    c.drawString(100, 660, f"Date: {student.admission_date}")

    # PHOTO
    if student.passport:
        c.drawImage(
            ImageReader(student.passport.path),
            400,
            680,
            width=120,
            height=120
        )

    # QR CODE
    qr_data = f"{student.admission_number}"
    qr = qrcode.make(qr_data)

    qr_path = f"media/id_cards/qr_{student.admission_number}.png"
    qr.save(qr_path)

    c.drawImage(qr_path, 100, 500, width=120, height=120)

    c.save()

    return file_path