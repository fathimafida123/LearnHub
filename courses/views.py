from django.shortcuts import render

# Create your views here.
# courses/views.py

from django.http import HttpResponse

def course_list(request):
    return HttpResponse("Welcome to LearnHub Courses")