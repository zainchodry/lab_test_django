from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from . models import *

class RegisterForm(UserCreationForm):
    Role_Choices = [
        ('admin', 'Admin'),
        ('patient', 'Patient'),
        ('lab_staff', 'Lab Staff')
    ]
    username = forms.CharField(label='Full-Name',required=True, widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.CharField(label='Email', required=True, widget=forms.EmailInput(attrs={'class':'form-control'}))
    password1 = forms.CharField(label='Password', required = True, widget=forms.PasswordInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(label='Confirm-Password', required = True, widget = forms.PasswordInput(attrs={'class':'form-control'}))
    role = forms.ChoiceField(label='Select-Role', required=True, choices=Role_Choices, widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role']


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Email', required=True, widget=forms.EmailInput(attrs={'class':'form-control'}))
    password = forms.CharField(label='Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))

    def clean(self):
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if email and password:
            try:
                user = User.objects.get(email=email)
                self.cleaned_data['username'] = user.username
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid Email And Password")
        return super().clean()


