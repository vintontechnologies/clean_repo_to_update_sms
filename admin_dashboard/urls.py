from django.urls import path

from . import views

app_name = "admin_dashboard"

urlpatterns = [

    path(
        "",
        views.dashboard,
        name="dashboard",
    ),

#     path(
#     "dashboard/",
#     views.attendance_dashboard,
#     name="dashboard",
# ),

]