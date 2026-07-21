from django.urls import path

from . import views

urlpatterns = [

    path(
        "report-card/<int:student_id>/<int:exam_id>/",
        views.report_card,
        name="report_card",
    ),

]