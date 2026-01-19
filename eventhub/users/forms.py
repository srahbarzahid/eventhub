from django import forms 
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class StudentSignUpForm(UserCreationForm):
    
    class Meta(UserCreationForm.Meta):
        model=CustomUser
        fields=('username','email')

    def save(self,commit=True):

        user=super().save(commit=False)
        user.is_student=True
        if commit:
            user.save()
        return user

    
class OrganizerSignUpForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model=CustomUser
        fields={'username','email'}
    
    def save(self,commit=True):

        user=super().save(commit=False)

        user.is_organizer=True
         # 🔑 Set status to pending: False
        user.is_organizer_active = False
        user.is_staff = False
        user.is_superuser = False

        if commit:
            user.save()
        return user
