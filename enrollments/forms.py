from django import forms
from django.contrib.auth import get_user_model
from courses.models import Course
from .models import Enrollment

User=get_user_model()
class EnrollmentForm(forms.ModelForm):
    class Meta:
        model=Enrollment
        fields=['student','course']
    def __init__(self,*args,instructor=None,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['student'].queryset=User.objects.filter(
            groups__name='Intern'
        ).distinct()
        if instructor is None:
            self.fields['course'].queryset=Course.objects.all()
        else:    
           self.fields['course'].queryset=Course.objects.filter(
             instructor=instructor
        )    
