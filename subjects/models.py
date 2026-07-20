from django.db import models
from django.urls import reverse

from courses.models import Course
from faculty.models import Faculty


class Subject(models.Model):
    subject_code = models.CharField(max_length=20, unique=True)
    subject_name = models.CharField(max_length=200)
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name='subjects')
    faculty = models.ForeignKey(Faculty, on_delete=models.PROTECT, related_name='subjects')
    semester = models.PositiveIntegerField()
    credit_hours = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['subject_name']
        indexes = [models.Index(fields=['subject_code'])]

    def __str__(self):
        return f"{self.subject_code} - {self.subject_name}"

    def get_absolute_url(self):
        return reverse('subjects:detail', kwargs={'pk': self.pk})
