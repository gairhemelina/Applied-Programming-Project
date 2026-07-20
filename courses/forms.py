from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_code', 'course_name', 'duration', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
