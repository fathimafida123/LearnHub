from django import forms
from .models import Course

class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = ['title', 'description', 'instructor']

    def __init__(self, *args, is_admin=False, **kwargs):
        super().__init__(*args, **kwargs)

        if not is_admin:
            self.fields.pop('instructor')