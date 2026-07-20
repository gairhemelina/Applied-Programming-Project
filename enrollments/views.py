from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import EnrollmentForm
from .models import Enrollment


class EnrollmentListView(ListView):
    model = Enrollment
    template_name = 'enrollments/list.html'
    context_object_name = 'enrollments'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(student__first_name__icontains=query) | Q(student__last_name__icontains=query) | Q(subject__subject_name__icontains=query))
        return queryset


class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollments/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Enrollment created successfully.')
        return super().form_valid(form)


class EnrollmentUpdateView(UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollments/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Enrollment updated successfully.')
        return super().form_valid(form)


class EnrollmentDetailView(DetailView):
    model = Enrollment
    template_name = 'enrollments/detail.html'


class EnrollmentDeleteView(DeleteView):
    model = Enrollment
    template_name = 'enrollments/confirm_delete.html'
    success_url = reverse_lazy('enrollments:list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Enrollment deleted successfully.')
        return super().delete(request, *args, **kwargs)
