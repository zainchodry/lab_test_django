from django.urls import path
from django.contrib.auth import views as auth_views
from .views import *
from . forms import LoginForm
urlpatterns = [
    path('', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html', authentication_form=LoginForm), name='login'),
    path('logout/', logout, name='logout'),
    path('profile/', profile, name='profile'),
]
