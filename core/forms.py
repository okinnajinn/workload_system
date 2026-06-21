from django import forms
from .models import Workload, Teacher, Discipline, LessonType, StudyGroup

class WorkloadForm(forms.ModelForm):
    class Meta:
        model = Workload
        fields = ['teacher', 'discipline', 'lesson_type', 'study_group', 'hours', 'semester', 'academic_year']
        widgets = {
            'teacher': forms.Select(attrs={'class': 'form-select'}),
            'discipline': forms.Select(attrs={'class': 'form-select'}),
            'lesson_type': forms.Select(attrs={'class': 'form-select'}),
            'study_group': forms.Select(attrs={'class': 'form-select'}),
            'hours': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'semester': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 12}),
            'academic_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2025/2026'}),
        }