from django import forms
from .models import TestBooking

class TestBookingForm(forms.ModelForm):
    class Meta:
        model = TestBooking
        fields = ['lab_test', 'booking_date']
        widgets = {
            'lab_test': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),
            'booking_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
        }
