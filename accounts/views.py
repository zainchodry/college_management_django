from django.shortcuts import render, redirect
from django.contrib import messages
from . models import *
from . forms import *
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account Were Created Successfully")
            return redirect('login')
    form = RegisterForm()
    return render(request, "register.html", {"form":form})


def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect('login')

class CustomLoginView(LoginView):
    template_name = 'login.html'
    authentication_form = LoginForm

    def get_success_url(self):
        user = self.request.user
        
        if user.role == 'student':
            return reverse_lazy('student_dashboard')

        return reverse_lazy('teacher_dashboard')
