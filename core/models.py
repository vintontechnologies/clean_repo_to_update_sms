from django.db import models


class SchoolSettings(models.Model):

    school_name = models.CharField(
        max_length=200,
        default="Matanomane Academy"
    )

    motto = models.CharField(
        max_length=255,
        blank=True
    )

    address = models.TextField(blank=True)

    phone = models.CharField(
        max_length=30,
        blank=True
    )

    email = models.EmailField(blank=True)

    website = models.URLField(blank=True)

    logo = models.ImageField(
        upload_to="school/logo/",
        blank=True,
        null=True
    )

    stamp = models.ImageField(
        upload_to="school/stamp/",
        blank=True,
        null=True
    )

    principal_name = models.CharField(
        max_length=150,
        blank=True
    )

    principal_signature = models.ImageField(
        upload_to="school/signatures/",
        blank=True,
        null=True
    )

    report_footer = models.TextField(blank=True)

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        verbose_name = "School Settings"
        verbose_name_plural = "School Settings"

    def save(self, *args, **kwargs):
        # Always keep only one record
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return self.school_name