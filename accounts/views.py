from django.shortcuts import render, redirect
from django.contrib import messages
from . models import *
from . forms import *
from django.contrib.auth import logout as auth_logout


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


def profile(request):
    return redirect(request, "profile.html")