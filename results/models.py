from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse

from examinations.models import Examination
from students.models import Student
from subjects.models import Subject


class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    exam = models.ForeignKey(Examination, on_delete=models.CASCADE, related_name='results')
    subject = models.ForeignKey(Subject, on_delete=models.PROTECT, related_name='results')
    obtained_marks = models.DecimalField(max_digits=6, decimal_places=2)
    grade = models.CharField(max_length=10, blank=True)
    grade_point = models.DecimalField(max_digits=4, decimal_places=2, default=0.0)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    remarks = models.TextField(blank=True)
    is_pass = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [models.Index(fields=['student', 'exam'])]

    def clean(self):
        super().clean()
        if self.obtained_marks is not None and self.exam and self.obtained_marks > self.exam.total_marks:
            raise ValidationError({'obtained_marks': 'Obtained marks cannot be greater than total marks.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        self.calculate_result()
        return super().save(*args, **kwargs)

    def calculate_result(self):
        if not self.exam:
            return
        total = float(self.exam.total_marks)
        obtained = float(self.obtained_marks)
        percentage = round((obtained / total) * 100, 2) if total else 0.0
        self.percentage = percentage
        if percentage >= 90:
            self.grade = 'A+'
            self.grade_point = 4.0
        elif percentage >= 80:
            self.grade = 'A'
            self.grade_point = 3.7
        elif percentage >= 70:
            self.grade = 'B+'
            self.grade_point = 3.3
        elif percentage >= 60:
            self.grade = 'B'
            self.grade_point = 3.0
        elif percentage >= 50:
            self.grade = 'C+'
            self.grade_point = 2.7
        elif percentage >= 40:
            self.grade = 'C'
            self.grade_point = 2.3
        else:
            self.grade = 'F'
            self.grade_point = 0.0
        self.is_pass = percentage >= 40
        if not self.remarks:
            self.remarks = 'Passed' if self.is_pass else 'Failed'

    def __str__(self):
        return f"{self.student} - {self.exam}"

    def get_absolute_url(self):
        return reverse('results:detail', kwargs={'pk': self.pk})
