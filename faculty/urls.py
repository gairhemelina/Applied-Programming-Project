from django.urls import path

from .views import (
    FacultyCreateView,
    FacultyDeleteView,
    FacultyDetailView,
    FacultyListView,
    FacultyUpdateView,
)

app_name = 'faculty'

urlpatterns = [
    path('', FacultyListView.as_view(), name='list'),
    path('add/', FacultyCreateView.as_view(), name='add'),
    path('<int:pk>/', FacultyDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', FacultyUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', FacultyDeleteView.as_view(), name='delete'),
]
