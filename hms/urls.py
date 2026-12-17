from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('doctors/',views.doctors,name='doctors'),
    path('patients/',views.patients,name='patients'),
    path('register/',views.register_patients,name='register'),
    path('login/',views.login_user,name='login'),
]





