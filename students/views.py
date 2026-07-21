from django.shortcuts import render, redirect

from django.contrib.auth import (
    authenticate,
    login,
    update_session_auth_hash
)

from django.contrib.auth.decorators import login_required



# =========================
# STUDENT LOGIN
# =========================

def student_login(request):

    if request.method == "POST":

        username = request.POST.get('username')

        password = request.POST.get('password')


        user = authenticate(
            request,
            username=username,
            password=password
        )


        if user is not None:

            login(
                request,
                user
            )


            # Force password change
            if user.profile.must_change_password:

                return redirect(
                    'password_change'
                )


            return redirect(
                'dashboard'
            )


    return render(
        request,
        'students/login.html'
    )




# =========================
# STUDENT DASHBOARD
# =========================

@login_required
def dashboard(request):

    return render(
        request,
        'students/dashboard.html'
    )




# =========================
# CHANGE PASSWORD
# =========================

@login_required
def password_change(request):


    if request.method == "POST":


        password1 = request.POST.get(
            'password1'
        )


        password2 = request.POST.get(
            'password2'
        )



        if password1 == password2:


            request.user.set_password(
                password1
            )


            request.user.save()



            # Disable forced password change

            request.user.profile.must_change_password = False


            request.user.profile.save()



            update_session_auth_hash(
                request,
                request.user
            )


            return redirect(
                'dashboard'
            )



    return render(
        request,
        'students/password_change.html'
    )