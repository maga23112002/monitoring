from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Result

def index(request):
    return render(request, 'monitor/index.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'monitor/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('monitoring')
    else:
        form = AuthenticationForm()
    return render(request, 'monitor/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('index')

@login_required
def monitoring(request):
    results = Result.objects.all().order_by('-timestamp')[:50]
    return render(request, 'monitor/monitoring.html', {'results': results})
