from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'hms/home.html')

def doctors(request):
    return render(request, 'hms/doctors.html')

def patients(request):
    return render(request, 'hms/patients.html')

def register_patients(request):
    if request.method=='POST':
        name=request.POST.get('name')
        age=request.POST.get('age')
        return HttpResponse(f"Patient name : {name} , Age : {age}")
    return render(request,'hms/register.html')
