from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

User=get_user_model()

class UserRegistrationForm(UserCreationForm):
    role=forms.ModelChoiceField(
        queryset=Group.objects.filter(name__in=['Intern','instructor']),
        empty_label='Select account type'
    )
    class Meta(UserCreationForm.Meta):
        model=User
        fields=('username','email')
        