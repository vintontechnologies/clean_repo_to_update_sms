from django.shortcuts import redirect



class PasswordChangeMiddleware:


    def __init__(self,get_response):

        self.get_response=get_response



    def __call__(self,request):


        if request.user.is_authenticated:


            if hasattr(request.user,'profile'):


                if request.user.profile.must_change_password:


                    if not request.path.startswith(
                        '/password-change/'
                    ):

                        return redirect(
                            '/password-change/'
                        )



        return self.get_response(request)