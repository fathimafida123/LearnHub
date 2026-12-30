from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required 
def dashboard(request):
    if request.user.groups.filter(name='Admin').exists():
        return render(request,'dashboard/admin_dashboard.html')
    elif request.user.groups.filter(name='Intern').exists():
        return render(request,'dashboard/intern_dashboard.html')
    elif request.user.groups.filter(name='instructor').exists():
        return render(request,'dashboard/instructor_dashboard.html')
    return render(request,'dashboard/dashboard.html')

