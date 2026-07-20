from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ResultForm
from .models import Result


class ResultListView(ListView):
    model = Result
    template_name = 'results/list.html'
    context_object_name = 'results'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(student__first_name__icontains=query) | Q(student__last_name__icontains=query) | Q(exam__exam_name__icontains=query))
        return queryset


class ResultCreateView(CreateView):
    model = Result
    form_class = ResultForm
    template_name = 'results/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Result created successfully.')
        return super().form_valid(form)


class ResultUpdateView(UpdateView):
    model = Result
    form_class = ResultForm
    template_name = 'results/form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Result updated successfully.')
        return super().form_valid(form)


class ResultDetailView(DetailView):
    model = Result
    template_name = 'results/detail.html'


class ResultDeleteView(DeleteView):
    model = Result
    template_name = 'results/confirm_delete.html'
    success_url = reverse_lazy('results:list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Result deleted successfully.')
        return super().delete(request, *args, **kwargs)
