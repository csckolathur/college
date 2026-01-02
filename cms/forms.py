from django import forms
from .models import Student

class MarkEntryForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        labels = {
            'rollnumber': 'Roll Number',
            'studentname': 'Student Name',
        }