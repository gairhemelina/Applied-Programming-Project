from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import FacultyForm
from .models import Faculty


class FacultyListView(ListView):
    model = Faculty
    template_name = 'faculty/list.html'
    context_object_name = 'faculty'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(faculty_id__icontains=query))
        return queryset


class FacultyCreateView(CreateView):
    model = Faculty
    form_class = FacultyForm
    template_name = 'faculty/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Faculty created successfully.')
        return super().form_valid(form)


class FacultyUpdateView(UpdateView):
    model = Faculty
    form_class = FacultyForm
    template_name = 'faculty/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Faculty updated successfully.')
        return super().form_valid(form)


class FacultyDetailView(DetailView):
    model = Faculty
    template_name = 'faculty/detail.html'


class FacultyDeleteView(DeleteView):
    model = Faculty
    template_name = 'faculty/confirm_delete.html'
    success_url = reverse_lazy('faculty:list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Faculty deleted successfully.')
        return super().delete(request, *args, **kwargs)
