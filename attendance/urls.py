from django.urls import path
from . import views

app_name = "attendance"

urlpatterns = [

    path("", views.attendance_home, name="home"),

    path(
        "class/<int:class_id>/",
        views.mark_attendance,
        name="mark_attendance",
    ),

    path(
        "save/<int:class_id>/",
        views.save_attendance,
        name="save_attendance",
    ),

    path(
        "history/",
        views.attendance_history,
        name="history",
    ),

    path(
        "history/<int:register_id>/",
        views.view_register,
        name="view_register",
    ),

    # NEW

    path(
        "export/excel/<int:register_id>/",
        views.export_excel,
        name="export_excel",
    ),

    path(
        "export/pdf/<int:register_id>/",
        views.export_pdf,
        name="export_pdf",
    ),

    path(
    "export/pdf/<int:register_id>/",
    views.export_pdf,
    name="export_pdf",
),

    path(
    "attendance/dashboard/",
    views.attendance_dashboard,
    name="dashboard",
),

]