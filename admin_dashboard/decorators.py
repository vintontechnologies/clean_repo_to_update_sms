from functools import wraps

from django.shortcuts import redirect
from django.contrib import messages


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("login")

        if not (request.user.is_staff or request.user.is_superuser):
            messages.error(
                request,
                "You are not authorized to access the Admin Dashboard."
            )
            return redirect("student_portal:dashboard")

        return view_func(request, *args, **kwargs)

    return wrapper