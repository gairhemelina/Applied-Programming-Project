from django.urls import path

from .views import (
    CourseCreateView,
    CourseDeleteView,
    CourseDetailView,
    CourseListView,
    CourseUpdateView,
)

app_name = 'courses'

urlpatterns = [
    path('', CourseListView.as_view(), name='list'),
    path('add/', CourseCreateView.as_view(), name='add'),
    path('<int:pk>/', CourseDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', CourseUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', CourseDeleteView.as_view(), name='delete'),
]
