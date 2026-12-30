from django.db import models
from courses.models import Course
# Create your models here.
class LearningMaterial(models.Model):
    course=models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )
    title=models.CharField(max_length=200)
    file=models.FileField(upload_to='learning_materials/')
    uploaded_at=models.DateTimeField(auto_now_add=True)
    url=models.URLField(blank=True,null=True)
    def __str__(self):
        return self.title
    