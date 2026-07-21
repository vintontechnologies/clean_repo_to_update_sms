from django.contrib import admin
from .models import SchoolSettings


@admin.register(SchoolSettings)
class SchoolSettingsAdmin(admin.ModelAdmin):

    list_display = (
        "school_name",
        "phone",
        "email",
    )