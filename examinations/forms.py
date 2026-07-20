from django import forms

from .models import Examination


class ExaminationForm(forms.ModelForm):
    class Meta:
        model = Examination
        fields = ['subject', 'exam_name', 'exam_type', 'exam_date', 'total_marks', 'pass_marks', 'semester', 'academic_year']
        widgets = {
            'exam_date': forms.DateInput(attrs={'type': 'date'}),
        }
