from django import forms
from .models import Project
from accounts.models import User

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        # --- 1. ADD 'project_file' TO THIS LIST ---
        fields = [
            'title', 
            'description', 
            'start_date', 
            'end_date', 
            'student', 
            'professor', 
            'status', 
            'visibility',
            'project_file'  # <-- This is the new field
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # --- Your existing code (all good) ---
        # Only show students in the student field
        self.fields['student'].queryset = User.objects.filter(role='student')
        # Only show professors in the professor field
        self.fields['professor'].queryset = User.objects.filter(role='professor')
        
        # Make visibility a radio/toggle style
        self.fields['visibility'].widget = forms.RadioSelect(
            choices=self.fields['visibility'].choices,
            # Add classes to make radio buttons horizontal and styled
            attrs={'class': 'flex items-center space-x-4 text-gray-200'}
        )
        
        # Add date input type and help text
        self.fields['start_date'].widget = forms.DateInput(
            attrs={'type': 'date', 'placeholder': 'YYYY-MM-DD'}
        )
        self.fields['start_date'].help_text = 'Format: YYYY-MM-DD'
        
        self.fields['end_date'].widget = forms.DateInput(
            attrs={'type': 'date', 'placeholder': 'YYYY-MM-DD'}
        )
        self.fields['end_date'].help_text = 'Format: YYYY-MM-DD (leave empty if ongoing)'
        
        # --- 2. ADD THIS LOOP ---
        # This applies the 'w-full' class to all fields 
        # so they fill the width of the form.
        
        for field_name, field in self.fields.items():
            # Don't apply w-full to radio buttons
            if not isinstance(field.widget, forms.RadioSelect):
                # Get existing classes, if any
                existing_classes = field.widget.attrs.get('class', '')
                
                # Add w-full
                field.widget.attrs['class'] = f'{existing_classes} w-full'.strip()