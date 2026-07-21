from decimal import Decimal

from decimal import Decimal
from django.db import models
from django.db.models import Sum
from django.core.exceptions import ValidationError
from django.utils import timezone



from django.core.exceptions import ValidationError
from django.db import models

from students.models import Student
from classes.models import AcademicYear, AcademicTerm, ClassRoom


class FeeCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Fee Category"
        verbose_name_plural = "Fee Categories"

    def __str__(self):
        return self.name


class FeeStructure(models.Model):
    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
    )

    term = models.ForeignKey(
        AcademicTerm,
        on_delete=models.CASCADE,
    )

    classroom = models.ForeignKey(
        ClassRoom,
        on_delete=models.CASCADE,
    )

    category = models.ForeignKey(
        FeeCategory,
        on_delete=models.CASCADE,
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    class Meta:
        ordering = [
            "academic_year",
            "term",
            "classroom",
            "category",
        ]

        unique_together = (
            "academic_year",
            "term",
            "classroom",
            "category",
        )

    def __str__(self):
        return (
            f"{self.classroom} | "
            f"{self.category} | "
            f"KES {self.amount}"
        )


class StudentFee(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE
    )

    term = models.ForeignKey(
        AcademicTerm,
        on_delete=models.CASCADE
    )

    fee_structure = models.ManyToManyField(
        FeeStructure,
        blank=True
    )

    total_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    balance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    STATUS = (
        ("Pending", "Pending"),
        ("Partial", "Partial"),
        ("Paid", "Paid"),
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="Pending"
    )

    def save(self, *args, **kwargs):

        self.balance = self.total_fee - self.amount_paid

        if self.balance <= 0:
            self.status = "Paid"
        elif self.amount_paid > 0:
            self.status = "Partial"
        else:
            self.status = "Pending"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student}"


class FeePayment(models.Model):

    METHODS = (
        ("Cash", "Cash"),
        ("Mpesa", "M-Pesa"),
        ("Bank", "Bank"),
    )

    student_fee = models.ForeignKey(
        StudentFee,
        on_delete=models.CASCADE,
        related_name="payments",
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    payment_method = models.CharField(
        max_length=20,
        choices=METHODS,
    )

    receipt_number = models.CharField(
        max_length=30,
        unique=True,
        blank=True,
    )

    transaction_code = models.CharField(
        max_length=100,
        blank=True,
    )

    paid_by = models.CharField(
        max_length=150,
        blank=True,
    )

    received_by = models.ForeignKey(
        "auth.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    payment_date = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-payment_date"]

    def clean(self):

        if self.student_fee_id:

            already_paid = self.student_fee.amount_paid

            if self.pk:
                previous = FeePayment.objects.get(pk=self.pk)
                already_paid -= previous.amount

            if already_paid + self.amount > self.student_fee.total_fee:
                raise ValidationError(
                    "Payment exceeds the student's outstanding balance."
                )

    def generate_receipt_number(self):

        year = timezone.now().year

        last_payment = (
            FeePayment.objects.filter(
                receipt_number__startswith=f"RCP{year}"
            )
            .order_by("-id")
            .first()
        )

        if last_payment:

            last_number = int(
                last_payment.receipt_number[-5:]
            )

        else:

            last_number = 0

        return f"RCP{year}{last_number + 1:05d}"

    def save(self, *args, **kwargs):

        self.full_clean()

        if not self.receipt_number:
            self.receipt_number = self.generate_receipt_number()

        super().save(*args, **kwargs)

        fee = self.student_fee

        fee.amount_paid = (
            fee.payments.aggregate(
                total=Sum("amount")
            )["total"]
            or Decimal("0.00")
        )

        fee.save()

    def __str__(self):
        return self.receipt_number