from django import forms
from django.contrib.auth.models import User

class SignupForms(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email','password']

    username=forms.CharField(
        label="Student Name"
    )
    email=forms.CharField(
        label="Email"
    )
    password=forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
        )
    )