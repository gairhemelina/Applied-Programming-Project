from django.urls import path

from .views import (
    EnrollmentCreateView,
    EnrollmentDeleteView,
    EnrollmentDetailView,
    EnrollmentListView,
    EnrollmentUpdateView,
)

app_name = 'enrollments'

urlpatterns = [
    path('', EnrollmentListView.as_view(), name='list'),
    path('add/', EnrollmentCreateView.as_view(), name='add'),
    path('<int:pk>/', EnrollmentDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', EnrollmentUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', EnrollmentDeleteView.as_view(), name='delete'),
]
