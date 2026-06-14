from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from .forms import UserProfileForm, CustomUserCreationForm
from .models import User # Make sure to import your User model

# Your existing views
def register(request):
    if request.user.is_authenticated:
        # Assuming you have a URL named 'root' or similar for your homepage
        # If not, you can change this to 'project_list'
        return redirect('project_list') 
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('profile')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form, 'is_login_page': True})

@never_cache
def custom_logout(request):
    logout(request)
    return redirect('/')

@login_required
def profile(request):
    user = request.user
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=user)
    return render(request, 'accounts/profile.html', {'form': form, 'user': user})


# --- NEW VIEWS FOR USER DIRECTORIES ---
# This is the code that was missing

@login_required
def student_list(request):
    """
    Displays a list of all users with the 'student' role.
    """
    # MODIFIED: Changed order_by from 'full_name' to 'username'
    students = User.objects.filter(role='student').order_by('username')
    context = {
        'users': students,
        'title': 'Student Directory',
        'description': 'Browse all students in the repository.'
    }
    return render(request, 'accounts/user_list.html', context)


@login_required
def professor_list(request):
    """
    Displays a list of all users with the 'professor' role.
    """
    # MODIFIED: Changed order_by from 'full_name' to 'username'
    professors = User.objects.filter(role='professor').order_by('username')
    context = {
        'users': professors,
        'title': 'Professor Directory',
        'description': 'Browse all professors in the repository.'
    }
    return render(request, 'accounts/user_list.html', context)

