from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')



from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html', {'user': request.user})

is_admin = lambda user : user.role == 'admin'

@user_passes_test(is_admin)
def admin_dashboard_view(request):
    users = CustomUser.objects.all()
    return render(request, 'accounts/admin_dashboard.html', {'users': users})

