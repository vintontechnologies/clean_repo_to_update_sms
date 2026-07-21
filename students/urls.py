from django.urls import path

from .views import (
    student_login,
    dashboard,
    password_change
)


urlpatterns = [

    path(
        '',
        student_login,
        name='login'
    ),


    path(
        'dashboard/',
        dashboard,
        name='dashboard'
    ),


    path(
        'password-change/',
        password_change,
        name='password_change'
    ),

]