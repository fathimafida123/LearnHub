from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Course
from django.contrib import messages
from django.db import transaction
from .forms import CourseForm,MaterialFormSet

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

@login_required
def create_course(request):

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='instructor').exists()

    if not is_admin and not is_instructor:
        return HttpResponse('You are not allowed to create courses')

    if not request.user.has_perm('courses.can_publish_course'):
        return HttpResponse('You dont have permission to create courses')

    if request.method == 'POST':
        form = CourseForm(request.POST, is_admin=is_admin)

        if form.is_valid():
            course = form.save(commit=False)

            if not is_admin:
                course.instructor = request.user

            course.save()

            messages.success(request, 'Course created successfully')
            return redirect('course_list')

    else:
        form = CourseForm(is_admin=is_admin)

    return render(request, 'courses/create_course.html', {'form': form})