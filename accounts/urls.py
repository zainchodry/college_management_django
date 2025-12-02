from django.urls import path
from . views import *
from . forms import LoginForm
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', register, name='register'),
    path('accounts/login/', CustomLoginView.as_view(), name='login'),
    path('logout', logout, name='logout'),
    
]
