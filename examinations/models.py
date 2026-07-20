from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse

from subjects.models import Subject


class Examination(models.Model):
    EXAM_TYPES = [('Midterm', 'Midterm'), ('Final', 'Final'), ('Quiz', 'Quiz'), ('Assignment', 'Assignment')]

    subject = models.ForeignKey(Subject, on_delete=models.PROTECT, related_name='examinations')
    exam_name = models.CharField(max_length=100)
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPES)
    exam_date = models.DateField()
    total_marks = models.PositiveIntegerField()
    pass_marks = models.PositiveIntegerField()
    semester = models.PositiveIntegerField()
    academic_year = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-exam_date']
        indexes = [models.Index(fields=['exam_date'])]

    def clean(self):
        super().clean()
        if self.pass_marks > self.total_marks:
            raise ValidationError({'pass_marks': 'Pass marks cannot be greater than total marks.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.exam_name} - {self.subject}"

    def get_absolute_url(self):
        return reverse('examinations:detail', kwargs={'pk': self.pk})
