from django.db import models
from django.urls import reverse


class Faculty(models.Model):
    faculty_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    qualification = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    joining_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['first_name', 'last_name']
        indexes = [models.Index(fields=['faculty_id'])]

    def __str__(self):
        return f"{self.faculty_id} - {self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse('faculty:detail', kwargs={'pk': self.pk})
