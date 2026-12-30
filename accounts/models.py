from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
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