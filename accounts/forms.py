from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserProfileForm(forms.ModelForm):

    # --- 1. Define your standard CSS classes ---
    
    INPUT_CLASSES = (
        'w-full mt-1 px-3 py-2 '
        'bg-[#0b1220] '
        'border border-gray-700 '
        'rounded-md text-gray-300 '
        'focus:outline-none '
        'focus:ring-2 focus:ring-amber-500'
    )
    
    TEXTAREA_CLASSES = INPUT_CLASSES + ' h-32'
    
    # --- 2. Define your form's model and fields ---
    
    class Meta:
        model = User
        fields = [
            'profile_picture', 
            'bio', 
            'phone_number', 
            'registration_number', 
            'specialization', 
            'research_interests'
        ]
        
        # ----- THIS IS THE FIX -----
        # Tell Django to use a simple file input, not the
        # "clearable" one with all the text.
        widgets = {
            'profile_picture': forms.FileInput,
        }
        # ---------------------------

    # --- 3. Add the __init__ method to apply the classes ---

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        all_fields = self.fields.keys()

        for field_name in all_fields:
            field = self.fields[field_name]
            
            # This 'if' block now styles the simple forms.FileInput
            if field_name == 'profile_picture':
                field.widget.attrs.update({
                    'class': (
                        'w-full text-sm text-gray-400 mt-2 ' # Added margin-top
                        'file:mr-4 file:py-2 file:px-4 '
                        'file:rounded-md file:border-0 file:font-semibold '
                        'file:bg-gray-700 file:text-gray-300 '
                        'hover:file:bg-gray-600'
                    )
                })

            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({
                    'class': self.TEXTAREA_CLASSES,
                    'rows': 4
                })
            
            elif isinstance(field.widget, forms.TextInput) or \
                 isinstance(field.widget, forms.EmailInput) or \
                 isinstance(field.widget, forms.NumberInput):
                field.widget.attrs.update({
                    'class': self.INPUT_CLASSES
                })

        # --- 4. (Optional) Customize specific fields ---
        
        self.fields['bio'].widget.attrs.update({
            'rows': 6,
            'class': self.INPUT_CLASSES + ' h-48'
        })
        
        self.fields['research_interests'].widget.attrs.update({
            'rows': 4,
            'class': self.INPUT_CLASSES + ' h-40'
        })


# =======================================================
# === ADD THIS NEW REGISTRATION FORM AT THE BOTTOM ======
# =======================================================
class CustomUserCreationForm(UserCreationForm):
    # Add your custom fields here
    full_name = forms.CharField(max_length=100, required=True, help_text='Your full name.')
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('professor', 'Professor'),
    )
    role = forms.ChoiceField(choices=ROLE_CHOICES, required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        # These are the fields that will be displayed on the form
        fields = UserCreationForm.Meta.fields + ('full_name', 'email', 'role',)

    def save(self, commit=True):
        # This special method saves the user and our custom fields
        user = super().save(commit=False)
        user.full_name = self.cleaned_data['full_name']
        user.role = self.cleaned_data['role']
        if commit:
            user.save()
        return user
