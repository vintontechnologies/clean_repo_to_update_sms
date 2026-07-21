from .models import SchoolSettings


def school_settings(request):

    return {

        "school": SchoolSettings.load()

    }