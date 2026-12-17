from django import forms
from django.contrib.auth.forms import UserCreationForm
from accounts.models import CustomUser

class PatientRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        
        user.role = CustomUser.Role.PATIENT

        if commit:
            user.save()

        return user
