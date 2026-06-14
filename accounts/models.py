from django.contrib.auth.models import AbstractUser
from django.db import models
from departments.models import Department

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('professor', 'Professor'),
    )
    # Role and Department
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Personal Information
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    phone_number = models.CharField(max_length=15, blank=True)
    
    # Academic Information
    registration_number = models.CharField(max_length=20, unique=True, null=True, blank=True)
    year_of_study = models.IntegerField(null=True, blank=True)  # Only for students
    specialization = models.CharField(max_length=100, blank=True)
    research_interests = models.TextField(blank=True)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
