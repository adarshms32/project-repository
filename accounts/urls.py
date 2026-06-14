from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Registration Path
    path('register/', views.register, name='register'),
    
    # Login Path (This is the corrected line)
    path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html',
        redirect_authenticated_user=True,
        extra_context={'is_login_page': True} # This must be a named argument
    ), name='login'),
    
    # Logout and Profile Paths
    path('logout/', views.custom_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('students/', views.student_list, name='student_list'),
    path('professors/', views.professor_list, name='professor_list'),
]
