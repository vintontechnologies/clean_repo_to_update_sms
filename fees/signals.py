from django.db.models import Sum
from django.db.models.signals import post_save
from django.dispatch import receiver

from students.models import Student
from .models import StudentFee, FeeStructure


@receiver(post_save, sender=Student)
def create_student_fee(sender, instance, created, **kwargs):
    """
    Automatically create a StudentFee record
    when a new student is admitted.
    """

    if not created:
        return

    structures = FeeStructure.objects.filter(
        classroom=instance.classroom
    )

    if not structures.exists():
        return

    for structure in structures:

        total_fee = (
            FeeStructure.objects.filter(
                classroom=instance.classroom,
                academic_year=structure.academic_year,
                term=structure.term,
            ).aggregate(
                total=Sum("amount")
            )["total"] or 0
        )

        StudentFee.objects.get_or_create(
            student=instance,
            academic_year=structure.academic_year,
            term=structure.term,
            defaults={
                "total_fee": total_fee
            }
        )