from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'role', 'department', 'registration_number', 'specialization', 'is_active']
    list_filter = ['role', 'department', 'is_staff', 'is_active']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Profile Information', {
            'fields': ('role', 'department', 'profile_picture', 'bio', 'phone_number')
        }),
        ('Academic Details', {
            'fields': ('registration_number', 'year_of_study', 'specialization', 'research_interests')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Profile Information', {
            'fields': ('role', 'department', 'profile_picture', 'bio', 'phone_number')
        }),
        ('Academic Details', {
            'fields': ('registration_number', 'year_of_study', 'specialization', 'research_interests')
        }),
    )

admin.site.register(User, CustomUserAdmin)
