from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from . models import *


class RegisterForm(UserCreationForm):
    Role_Choices = [
        ('student', 'Student'),
        ('teacher', 'Teacher')
    ]
    username = forms.CharField(label='Full-Name', widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter Your Full Name'}))
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Enter Your Email'}))
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter Your Password'}))
    password2 = forms.CharField(label='Confirm-Password', widget=forms.PasswordInput(attrs={'class':'form-control', 'placeholder':'Enter Your Confirm Password'}))
    role = forms.ChoiceField(label='Role', choices=Role_Choices, widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role']


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Email', widget=forms.EmailInput(attrs={'class':'form-control'}))
    password = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))

    def clean(self):
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if email and password:
            try:
                user = User.objects.get(email=email)
                self.cleaned_data['username'] = user.username
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid Email or Password")
        return super().clean()
    
