from django.db import models
from accounts.models import User  # Custom user model

class Project(models.Model):
    STATUS_CHOICES = [
        ('Ongoing', 'Ongoing'),
        ('Completed', 'Completed'),
    ]
    VISIBILITY_CHOICES = [
        ('public', 'Public'),
        ('private', 'Private'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    student = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'student'},
        related_name='student_projects'
    )
    professor = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'professor'},
        related_name='professor_projects'
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Ongoing')
    visibility = models.CharField(max_length=10, choices=VISIBILITY_CHOICES, default='private')
    project_file = models.FileField(upload_to='project_files/', blank=True, null=True, verbose_name="Project File")

    # This is the new field for the starring functionality
    starred_by = models.ManyToManyField(User, related_name='starred_projects', blank=True)

    def __str__(self):
        return self.title

