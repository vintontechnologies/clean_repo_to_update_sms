from django.urls import path
from . import views

app_name = "fees"

urlpatterns = [
    path(
        "",
        views.dashboard,
        name="dashboard",
    ),

    path(
        "students/",
        views.student_fee_list,
        name="student_fee_list",   # changed
    ),

    path(
        "students/<int:pk>/",
        views.student_fee_detail,
        name="student_fee_detail",
    ),

    path(
        "payments/",
        views.payment_list,
        name="payments",
    ),

    path(
        "payments/add/",
        views.add_payment,
        name="add_payment",
    ),

    path(
        "generate/",
        views.generate_fees,
        name="generate_fees",
    ),

    path(
       "statement/<int:pk>/",
       views.fee_statement_pdf,
       name="fee_statement",
    ),

    path(
       "generate/",
       views.generate_fees,
       name="generate_fees",
    ),

    path(
        "receipt/<int:pk>/",
        views.payment_receipt,
        name="payment_receipt",
    ),

    path(
    "categories/",
    views.category_list,
    name="categories",
),

path(
    "categories/add/",
    views.add_category,
    name="add_category",
),

path(
    "structure/",
    views.structure_list,
    name="structure_list",
),

path(
    "structure/add/",
    views.add_structure,
    name="add_structure",
),

path(
    "structure/<int:pk>/edit/",
    views.edit_structure,
    name="edit_structure",
),

path(
    "structure/<int:pk>/delete/",
    views.delete_structure,
    name="delete_structure",
),


]