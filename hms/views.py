from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import PatientRegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login

def home(request):
    return render(request, 'hms/home.html')

def doctors(request):
    return render(request, 'hms/doctors.html')

def patients(request):
    return render(request, 'hms/patients.html')

def register_patients(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = PatientRegistrationForm()

    return render(request, 'hms/register.html', {'form': form,'show navbar':False})


def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'hms/login.html', {'form': form,'show navbar':False})
