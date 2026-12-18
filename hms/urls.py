from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('doctors/',views.doctors,name='doctors'),
    path('patients/',views.patients,name='patients'),
    path('register/',views.register_patients,name='register'),
    path('login/',views.login_user,name='login'),
    path('patient-dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('doctor-dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.logout_user, name='logout'),
    path('book_appointment/', views.book_appointment, name='book_appointment'),
    path('my_appointments/', views.my_appointments, name='my_appointments'),
    # path('patient_profile/', views.patient_profile, name='patient_profile'),
]





