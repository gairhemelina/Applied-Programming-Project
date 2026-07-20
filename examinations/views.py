from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ExaminationForm
from .models import Examination


class ExaminationListView(ListView):
    model = Examination
    template_name = 'examinations/list.html'
    context_object_name = 'examinations'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(exam_name__icontains=query) | Q(subject__subject_name__icontains=query))
        return queryset


class ExaminationCreateView(CreateView):
    model = Examination
    form_class = ExaminationForm
    template_name = 'examinations/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Examination created successfully.')
        return super().form_valid(form)


class ExaminationUpdateView(UpdateView):
    model = Examination
    form_class = ExaminationForm
    template_name = 'examinations/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Examination updated successfully.')
        return super().form_valid(form)


class ExaminationDetailView(DetailView):
    model = Examination
    template_name = 'examinations/detail.html'


class ExaminationDeleteView(DeleteView):
    model = Examination
    template_name = 'examinations/confirm_delete.html'
    success_url = reverse_lazy('examinations:list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Examination deleted successfully.')
        return super().delete(request, *args, **kwargs)
