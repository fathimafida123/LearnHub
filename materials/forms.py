from django import forms
from .models import LearningMaterial
from courses.models import Course

class LearningMaterialForm(forms.ModelForm):

    class Meta:
        model = LearningMaterial
        fields = ['course', 'title', 'file', 'url']

    def __init__(self, *args, instructor=None, is_admin=False, **kwargs):
        super().__init__(*args, **kwargs)

        if is_admin:
            self.fields['course'].queryset = Course.objects.all()
        else:
            self.fields['course'].queryset = Course.objects.filter(
                instructor=instructor
            )