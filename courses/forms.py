from django import forms
from .models import Course
from django.forms import inlineformset_factory
from materials.models import LearningMaterial

class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = ['title', 'description', 'instructor']

    def __init__(self, *args, is_admin=False, **kwargs):
        super().__init__(*args, **kwargs)

        if not is_admin:
            self.fields.pop('instructor')
    def clean_title(self):
        title=self.cleaned_data['title']
        if len(title.strip())<3:
            raise forms.ValidationError(
                'Course title must contsin at least 3 characters.'
            )        
        return title
    def clean_description(self):
        description=self.cleaned_data['description']
        if len(description.strip())<10:
            raise forms.ValidationError(
                'Course description must contsin at least 10 characters'
            )
        return description
MaterialFormSet=inlineformset_factory(
    Course,
    LearningMaterial,
    fields=['title','file','url'],
    extra=3,
    can_delete=True
)