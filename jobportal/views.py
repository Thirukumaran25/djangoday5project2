from django.shortcuts import render ,redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import JobSeekerUserCreationForm 

# Create your views here.

def home(request):
    return render(request, 'home.html')

def login(request):
    if request.method=='POST':
        form = JobSeekerUserCreationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('jobs')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = JobSeekerUserCreationForm(request.POST) 
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful. Welcome to the job portal!")
            return redirect('jobs')
    else:
        form = JobSeekerUserCreationForm()
    return render(request, 'register.html', {'form': form})

def logout(request):
    return redirect(request,'home')

@login_required
def jobs(request):
    job_listings = [
        {'title': 'Software Engineer', 'company': 'Tech Solutions Inc.', 'location': 'San Francisco'},
        {'title': 'Product Manager', 'company': 'Innovate Co.', 'location': 'New York'},
        {'title': 'UX Designer', 'company': 'Creative Labs', 'location': 'Remote'},
    ]
    return render(request, 'jobes.html', {'jobs': job_listings})





from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import JobSeekerUserCreationForm # Use the correct form name

# Create your views here.

def home(request):
    return render(request, 'home.html')

def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                auth_login(request, user) # Use the aliased login
                messages.success(request, f"Welcome back, {username}!")
                return redirect('jobs')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = JobSeekerUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user) # Use the aliased login
            messages.success(request, "Registration successful. Welcome to the job portal!")
            return redirect('jobs')
    else:
        form = JobSeekerUserCreationForm()
    return render(request, 'register.html', {'form': form})

def logout(request):
    auth_logout(request) # Use the aliased logout
    messages.info(request, "You have been logged out.")
    return redirect('home')

@login_required
def jobs(request):
    job_listings = [
        {'title': 'Software Engineer', 'company': 'Tech Solutions Inc.', 'location': 'San Francisco'},
        {'title': 'Product Manager', 'company': 'Innovate Co.', 'location': 'New York'},
        {'title': 'UX Designer', 'company': 'Creative Labs', 'location': 'Remote'},
    ]
    return render(request, 'jobs.html', {'jobs': job_listings})