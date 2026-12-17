from django.db import models
from accounts.models import CustomUser

class Doctor(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'DOCTOR'}
    )

    specialization = models.CharField(max_length=100,blank=True)
    department = models.CharField(max_length=100,blank=True)
    phone = models.CharField(max_length=15,blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Patient(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'PATIENT'}
    )

    age = models.IntegerField()
    phone = models.CharField(max_length=10)
    address = models.TextField()

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Appointment(models.Model):

    user = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'DOCTOR'}
    )

    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    phone = models.TextField()

    def __str__(self):
        return f"{self.patient} - {self.doctor}"