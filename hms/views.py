from django.shortcuts import render,redirect
# from django.http import HttpResponse
from .forms import PatientRegistrationForm,AppointmentForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from accounts.models import CustomUser
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import Patient,Appointment,Doctor

def home(request):
    return render(request, 'hms/home.html')

def doctors(request):
    available_doctors=Doctor.objects.select_related('user').all()
    return render(request, 'hms/doctors.html',{'doctors':available_doctors,'show_navbar':True})

def patients(request):
    return render(request, 'hms/patients.html')

def register_patients(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)

        if form.is_valid():
            user=form.save()
            Patient.objects.create(user=user)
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
    doctor=Doctor.objects.get(user=request.user)
    appointments=Appointment.objects.filter(doctor=doctor).order_by('appointment_date','appointment_time')
    return render(request,'hms/doctor_dashboard.html',{'appointments':appointments,'show_navbar':True})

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

@login_required
def book_appointment(request):
    if request.user.role != CustomUser.Role.PATIENT:
        return redirect('home')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = Patient.objects.get(user=request.user)
            appointment.save()
            return redirect('patient_dashboard')
    else:
        form = AppointmentForm()
    return render(request, 'hms/book_appointment.html', {'form': form})

@login_required
def my_appointments(request):
    if request.user.role != CustomUser.Role.PATIENT:
        return redirect('home')
    patient = Patient.objects.get(user=request.user)
    appointments = Appointment.objects.filter(patient=patient)
    return render(request,'hms/my_appointments.html',{'appointments': appointments})


