from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES=(
        ('admin','Admin'),
        ('instructor','Instructor'),
        ('student','Student'),

    )
    role=models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='student'
    )
    def __str__(self):
        return self.username

class UserProfile(models.Model):
    user=models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE
    )
    phone=models.CharField(max_length=50,blank=True)
    bio=models.TextField(blank=True)

    def __str__(self):
        return self.user.username