from django.urls import path

from .views import (
    ExaminationCreateView,
    ExaminationDeleteView,
    ExaminationDetailView,
    ExaminationListView,
    ExaminationUpdateView,
)

app_name = 'examinations'

urlpatterns = [
    path('', ExaminationListView.as_view(), name='list'),
    path('add/', ExaminationCreateView.as_view(), name='add'),
    path('<int:pk>/', ExaminationDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', ExaminationUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', ExaminationDeleteView.as_view(), name='delete'),
]
