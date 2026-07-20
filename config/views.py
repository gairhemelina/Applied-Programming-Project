from django.views.generic import TemplateView

from courses.models import Course
from enrollments.models import Enrollment
from examinations.models import Examination
from faculty.models import Faculty
from results.models import Result
from students.models import Student
from subjects.models import Subject


class DashboardView(TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['total_courses'] = Course.objects.count()
        context['total_subjects'] = Subject.objects.count()
        context['total_faculty'] = Faculty.objects.count()
        context['total_enrollments'] = Enrollment.objects.count()
        context['total_exams'] = Examination.objects.count()
        context['total_results'] = Result.objects.count()
        context['recent_students'] = Student.objects.order_by('-created_at')[:5]
        context['recent_exams'] = Examination.objects.order_by('-exam_date')[:5]
        context['recent_results'] = Result.objects.select_related('student', 'exam').order_by('-id')[:5]
        return context


class ReportsView(TemplateView):
    template_name = 'reports.html'
