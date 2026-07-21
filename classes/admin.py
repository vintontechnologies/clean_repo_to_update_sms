from django.contrib import admin

from .models import (
    AcademicYear,
    AcademicTerm,
    ClassLevel,
    Stream,
    ClassRoom,
)


# ==========================================
# Academic Year
# ==========================================

@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "-name",
    )


# ==========================================
# Academic Term
# ==========================================

@admin.register(AcademicTerm)
class AcademicTermAdmin(admin.ModelAdmin):
    list_display = (
        "academic_year",
        "name",
        "term_order",
        "start_date",
        "end_date",
        "is_active",
    )

    list_filter = (
        "academic_year",
        "is_active",
    )

    # REQUIRED for autocomplete_fields
    search_fields = (
        "name",
        "academic_year__name",
    )

    autocomplete_fields = (
        "academic_year",
    )

    ordering = (
        "academic_year",
        "term_order",
    )


# ==========================================
# Class Level
# ==========================================

@admin.register(ClassLevel)
class ClassLevelAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "order",
    )

    search_fields = (
        "name",
        "code",
    )

    ordering = (
        "order",
    )


# ==========================================
# Stream
# ==========================================

@admin.register(Stream)
class StreamAdmin(admin.ModelAdmin):
    list_display = (
        "name",
    )

    search_fields = (
        "name",
    )


# ==========================================
# Classroom
# ==========================================

@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    list_display = (
        "academic_year",
        "class_level",
        "stream",
        "capacity",
    )

    list_filter = (
        "academic_year",
        "class_level",
        "stream",
    )

    search_fields = (
        "academic_year__name",
        "class_level__name",
        "class_level__code",
        "stream__name",
    )

    autocomplete_fields = (
        "academic_year",
        "class_level",
        "stream",
    )

    ordering = (
        "academic_year",
        "class_level",
        "stream",
    )