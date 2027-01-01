from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm,UserProfileForm
from .models import UserProfile
# from django.contrib.auth.models import Group,Permission
def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm(request)

    return render(request, 'accounts/login.html', {'form': form})

#registration
@login_required
def user_register(request):
    if not request.user.groups.filter(name='Admin').exists():
        return redirect('dashboard')
    if request.method=='POST':
        form=UserRegistrationForm(request.POST)
        if form.is_valid():
            user=form.save()
            selected_group=form.cleaned_data['role']
            user.groups.add(selected_group)
            UserProfile.objects.create(user=user)
            return redirect('dashboard') 
    else:
        form=UserRegistrationForm()
    return render(request,'accounts/register.html',{'form':form})        

@login_required
def user_profile(request):
    profile,created=UserProfile.objects.get_or_create(user=request.user)

    if request.method=='POST':
        form=UserProfileForm(request.POST,instance=profile) #Tells Django which existing profile should be updated.

        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form=UserProfileForm(instance=profile)        

    return render(request,'accounts/profile.html',{
        'form':form,
        'profile':profile
    })

@login_required
def user_logout(request):
    if request.method=='POST':
      logout(request)
      return redirect('login')



# def setup_group_permissions():
#     admin_group=Group.objects.get(name='Admin')
#     instructor_group=Group.objects.get(name='instructor')

#     all_permissions=Permission.objects.all()

#     admin_group.permissions.set(all_permissions)

#     manage_permission=Permission.objects.get(
#         codename='can_manage_enrollments'
#     )
#     instructor_group.permissions.add(manage_permission)