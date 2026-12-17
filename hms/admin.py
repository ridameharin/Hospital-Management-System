from django.contrib import admin
from .models import Doctor,Patient,Appointment
from django import forms
from django.db import transaction
from accounts.models import CustomUser

admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)

