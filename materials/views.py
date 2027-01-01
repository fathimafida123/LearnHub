from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import LearningMaterialForm
from django.contrib import messages
from .models import LearningMaterial

@login_required
def material_list(request):
    if request.user.groups.filter(name='Admin').exists():
        materials=LearningMaterial.objects.all()
    elif request.user.groups.filter(name='instructor').exists():
        materials=LearningMaterial.objects.filter(
            course__instructor=request.user
        )    
    elif request.user.groups.filter(name='Intern').exists():
        materials=LearningMaterial.objects.filter(
            course__students=request.user
        )    
    else:
        materials=LearningMaterial.objects.none()
    return render(
        request,
        'materials/material_list.html',
        {'materials':materials}
    )        

@login_required
@login_required
def upload_material(request):

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='instructor').exists()

    if not is_admin and not is_instructor:
        return redirect('dashboard')

    instructor = None if is_admin else request.user

    if request.method == 'POST':
        form = LearningMaterialForm(
            request.POST,
            request.FILES,
            instructor=instructor,
            is_admin=is_admin
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Materials uploaded successfully')
            return redirect('material_list')

    else:
        form = LearningMaterialForm(
            instructor=instructor,
            is_admin=is_admin
        )

    return render(
        request,
        'materials/upload_material.html',
        {'form': form}
    )