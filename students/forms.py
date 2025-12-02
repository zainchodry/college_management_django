from django import forms
from .models import StudentProfile

class AdmissionForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ["full_name", "father_name", "age", "address", "phone"]
