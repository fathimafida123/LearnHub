from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required,permission_required
from django.contrib import messages
from .forms import EnrollmentForm


@login_required
@permission_required ('enrollments.can_manage_enrollments',raise_exception=True)

def assign_course(request):
    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='instructor').exists()

    if not is_admin and not is_instructor:
        return redirect('dashboard')

    instructor=None if is_admin else request.user



    if request.method == 'POST':
        form = EnrollmentForm(
            request.POST,
            instructor=instructor
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Intern assigned successfully!')
            return redirect('course_list')

    else:
        form = EnrollmentForm(instructor=instructor)

    return render(
        request,
        'enrollments/assign_course.html',
        {'form': form}
    )