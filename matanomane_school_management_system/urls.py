from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    path('attendance/', include('attendance.urls')),

    path('students/', include('students.urls')),

    path('reports/', include('reports.urls')),

    path('admin_dashboard/', include('admin_dashboard.urls')),

    path('', include('student_portal.urls')),
    path('fees/', include('fees.urls')),
]


# MEDIA FILES (passport images, etc.)
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )