from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse

from students.models import Student
from subjects.models import Subject


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    subject = models.ForeignKey(Subject, on_delete=models.PROTECT, related_name='enrollments')
    academic_year = models.CharField(max_length=20)
    semester = models.PositiveIntegerField()
    enrollment_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('student', 'subject')
        ordering = ['-enrollment_date']
        indexes = [models.Index(fields=['academic_year', 'semester'])]

    def clean(self):
        super().clean()
        if self.student and self.subject and self.student.course != self.subject.course:
            raise ValidationError({'subject': 'Selected subject does not belong to the student\'s course.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.subject}"

    def get_absolute_url(self):
        return reverse('enrollments:detail', kwargs={'pk': self.pk})
