from django.urls import path

from .views import (
    SubjectCreateView,
    SubjectDeleteView,
    SubjectDetailView,
    SubjectListView,
    SubjectUpdateView,
)

app_name = 'subjects'

urlpatterns = [
    path('', SubjectListView.as_view(), name='list'),
    path('add/', SubjectCreateView.as_view(), name='add'),
    path('<int:pk>/', SubjectDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', SubjectUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', SubjectDeleteView.as_view(), name='delete'),
]
