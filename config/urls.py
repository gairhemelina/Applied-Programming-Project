from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

from .views import DashboardView, ReportsView

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('reports/', ReportsView.as_view(), name='reports'),
    path('students/', include('students.urls', namespace='students')),
    path('courses/', include('courses.urls', namespace='courses')),
    path('subjects/', include('subjects.urls', namespace='subjects')),
    path('faculty/', include('faculty.urls', namespace='faculty')),
    path('enrollments/', include('enrollments.urls', namespace='enrollments')),
    path('examinations/', include('examinations.urls', namespace='examinations')),
    path('results/', include('results.urls', namespace='results')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
