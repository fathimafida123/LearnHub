from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Course
def course_list(request):
    if request.user.groups.filter(name='Admin').exists():
        courses=Course.objects.all()
    elif request.user.groups.filter(name='instructor').exists():
        courses=Course.objects.filter(instructor=request.user)
    elif request.user.groups.filter(name='Intern').exists():
        courses = Course.objects.filter(students=request.user)
    else:
        courses=Course.objects.none()
    return render(
        request,
        'courses/course_list.html',
        {'courses':courses}

    )        

