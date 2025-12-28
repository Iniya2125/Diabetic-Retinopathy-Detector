from django import forms
from .models import Patient_Report

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient_Report
        fields = ['patient_name', 'years_diabetes', 'weight', 'leftRetina', 'rightRetina']
        widgets = {
            'leftRetina': forms.FileInput(attrs={'accept': 'image/*'}),
            'rightRetina': forms.FileInput(attrs={'accept': 'image/*'}),
        }
        