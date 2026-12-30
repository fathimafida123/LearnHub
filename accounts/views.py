from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm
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
            return redirect('dashboard') 
    else:
        form=UserRegistrationForm()
    return render(request,'accounts/register.html',{'form':form})        


@login_required
def user_logout(request):
    if request.method=='POST':
      logout(request)
      return redirect('login')
