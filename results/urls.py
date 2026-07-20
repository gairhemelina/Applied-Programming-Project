from django.urls import path

from .views import (
    ResultCreateView,
    ResultDeleteView,
    ResultDetailView,
    ResultListView,
    ResultUpdateView,
)

app_name = 'results'

urlpatterns = [
    path('', ResultListView.as_view(), name='list'),
    path('add/', ResultCreateView.as_view(), name='add'),
    path('<int:pk>/', ResultDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', ResultUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', ResultDeleteView.as_view(), name='delete'),
]
