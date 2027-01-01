from django.urls import path
from . import views

urlpatterns = [
    path('assign/', views.assign_course, name='assign_course'),
]