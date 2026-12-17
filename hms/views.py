from django.shortcuts import render,redirect
# from django.http import HttpResponse
from .forms import PatientRegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from accounts.models import CustomUser
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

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

    return render(request, 'hms/register.html', {'form': form,'show_navbar':False})


def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.role==CustomUser.Role.PATIENT:
                return redirect('patient_dashboard')
            elif user.role==CustomUser.Role.DOCTOR:
                return redirect('doctor_dashboard')
            elif user.role==CustomUser.Role.ADMIN:
                return redirect('admin_dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'hms/login.html', {'form': form,'show_navbar':False})

@login_required
def patient_dashboard(request):
    if request.user.role != CustomUser.Role.PATIENT:
        return redirect('home')
    return render(request,'hms/patient_dashboard.html',{'show_navbar':True})

@login_required
def doctor_dashboard(request):
    if request.user.role != CustomUser.Role.DOCTOR:
        return redirect('home')
    return render(request,'hms/doctor_dashboard.html',{'show_navbar':True})

@login_required
def admin_dashboard(request):
    if request.user.role != CustomUser.Role.ADMIN:
        return redirect('home')
    return render(request,'hms/admin_dashboard.html',{'show_navbar':True})

@login_required
def logout_user(request):
    if request.method=='POST':
        logout(request)
        return redirect('login')
    return redirect('home')
