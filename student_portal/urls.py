from django.urls import path
from . import views

app_name = "student_portal"

urlpatterns = [

    path(
        "",
        views.student_login,
        name="login",
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard",
    ),

    path(
        "subjects/",
        views.my_subjects,
        name="subjects",
    ),

    path(
        "password-change/",
        views.password_change,
        name="password_change",
    ),

    path(
        "logout/",
        views.student_logout,
        name="logout",
    ),

    path(
    "results/",
    views.my_results,
    name="results",
),
    path(
    "report-card/",
    views.report_card,
    name="report_card",
),

path(
    "report-card/<int:summary_id>/",
    views.view_report,
    name="view_report",
),

path(
    "download-report/<int:summary_id>/",
    views.download_report,
    name="download_report",
),

path(
    "myattendance/",
    views.myattendance,
    name="myattendance",
),


path(
    "fees/",
    views.my_fees,
    name="fees",
),

path(
    "fees/statement/",
    views.fee_statement,
    name="fee_statement",
),

path(
    "ledger/<int:pk>/",
    views.student_ledger,
    name="student_ledger",
),


path(
    "my-fees/",
    views.my_fees,
    name="my_fees",
),

path(
    "profile/",
    views.my_profile,
    name="profile",
),

]