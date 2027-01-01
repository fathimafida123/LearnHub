from django.db import models
from django.conf import settings
# from django.contrib.auth.mo


class Course(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    instructor=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={
            'groups__name':'instructor'
        }
    )
    students=models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='enrollments.Enrollment',
        related_name='enrolled_courses'
        
    )
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        permissions=[
            ('can_publish_course','Can publish course'),
        ]
    def __str__(self):
        return self.title
