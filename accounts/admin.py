from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import  CustomUser,UserProfile

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    pass
   



admin.site.register(UserProfile)