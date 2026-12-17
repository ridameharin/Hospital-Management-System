from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import PatientRegistrationForm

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

    return render(request, 'hms/register.html', {'form': form})
