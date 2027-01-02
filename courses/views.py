from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Course
from django.contrib import messages
from django.db import transaction
from .forms import CourseForm,MaterialFormSet
from django.views.decorators.http import require_POST

def course_list(request):
    is_admin=request.user.groups.filter(name='Admin').exists()
    is_instructor=request.user.groups.filter(name='instructor').exists()
    if is_admin:
        courses=Course.objects.all()
    elif is_instructor:
        courses=Course.objects.filter(instructor=request.user)
    elif request.user.groups.filter(name='Intern').exists():
        courses = Course.objects.filter(students=request.user)
    else:
        courses=Course.objects.none()
    return render(
        request,
        'courses/course_list.html',
        {'courses':courses,
         'is_admin':is_admin,
         'is_instructor':is_instructor}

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
        formset=MaterialFormSet(
            request.POST,
            request.FILES,
            prefix='materials'
        )

        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
              course = form.save(commit=False)
    
              if not is_admin:
                course.instructor = request.user

              course.save()

              formset.instance=course
              formset.save()

            messages.success(request, 'Course created successfully')
            return redirect('course_list')

    else:
        form = CourseForm(is_admin=is_admin)
        formset=MaterialFormSet(prefix='materials')

    return render(request, 'courses/create_course.html', {'form': form,'formset':formset})

@login_required
def edit_course(request,course_id):
    is_admin=request.user.groups.filter(name='Admin').exists()
    is_instructor=request.user.groups.filter(name='instructor').exists()

    if not is_admin and not is_instructor:
        return HttpResponse('You are not allowed tot edit courses')
    if not request.user.has_perm('courses.can_publish_course'):
        return HttpResponse('You dont have permission to edit courses')
    
    # Get the existing course
    if is_admin:

        course=get_object_or_404(Course,id=course_id)
    else:
        course=get_object_or_404(
            Course,
            id=course_id,
            instructor=request.user
        )
    if request.method=='POST':
        form=CourseForm(
            request.POST,
            instance=course,
            is_admin=is_admin
        )
        formset=MaterialFormSet(
            request.POST,
            request.FILES,
            instance=course,
            prefix='materials'
        )
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                form.save()
                formset.save()
            messages.success(request,'Course updated successfully')
            return redirect('course_list')
        # When user opens the edit page
    else:
        form=CourseForm(
            instance=course,
            is_admin=is_admin
        )
        formset=MaterialFormSet(
            instance=course,
            prefix='materials'
        )
    return render(
        request,
        'courses/edit_course.html',
        {
            'form':form,
            'formset':formset

        }

    )    

@login_required
@require_POST

def delete_course(request,course_id):

    is_admin=request.user.groups.filter(name='Admin').exists()
    is_instructor=request.user.groups.filter(name='instructor').exists()

    if not is_admin and not is_instructor:
        return HttpResponse('you are not allowed to delete courses')
    if not request.user.has_perm('courses.can_publish_course'):
        return HttpResponse('you dont have permission to delete course')
    if is_admin:
        course =get_object_or_404(
            Course,
            id=course_id
        )
    else:
        course=get_object_or_404(
            Course,
            id=course_id,
            instructor=request.user
        )    
    course.delete()

    messages.success(request,'Course deleted Successfully')
    return redirect('course_list')

