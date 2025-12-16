from django import forms
from .models import TestReport

class TestReportForm(forms.ModelForm):
    class Meta:
        model = TestReport
        fields = ['report_file', 'remarks']
        widgets = {
            'report_file': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control'
                }
            ),
            'remarks': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Enter remarks here'
                }
            ),
        }
