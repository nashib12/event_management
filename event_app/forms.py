from django import forms

from .models import UserProfile, Event, Venue
from .validators import email_validate

class RegistrationForm(forms.Form):
    username = forms.CharField(label="", widget=forms.TextInput(attrs={'class' : 'form-control fs-5 mb-3', 'placeholder' : "Enter your username"}))
    first_name = forms.CharField(label="", widget=forms.TextInput(attrs={'class' : 'form-control fs-5 mb-3', 'placeholder' : "Enter your first name"}))
    last_name = forms.CharField(label="", widget=forms.TextInput(attrs={'class' : 'form-control fs-5 mb-3', 'placeholder' : "Enter your last name"}))
    email = forms.EmailField(label="", widget=forms.EmailInput(attrs={'class':'form-control fs-5 mb-3', 'placeholder':'Enter your email address'}))
    password = forms.CharField(label="", widget=forms.PasswordInput(attrs={'class' : 'form-control fs-5 mb-3', 'placeholder' : 'Enter a password'}))
    cpassword = forms.CharField(label="", widget=forms.PasswordInput(attrs={'class' : 'form-control fs-5 mb-3', 'placeholder' : 'Confirm Password'}))

    
class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('contact', 'address', 'profile_pic')
        
        labels = {
            'contact' : '',
            'address' : '',
            'profile_pic' : 'Chose your profile picture'
        }       
        
        widgets = {
            'contact' : forms.TextInput(attrs={'class':'form-control mb-3 fs-5', 'placeholder':'Contact'}),
            'address' : forms.TextInput(attrs={'class':'form-control mb-3 fs-5', 'placeholder':'Address'}),
            'profile_pic' : forms.FileInput(attrs={'class':'form-control mt-1 mb-3 fs-5'})
        } 
        
class VenueForm(forms.ModelForm):
    class Meta:
        model = Venue
        fields = ('name', 'address', 'contact', 'email', 'website', 'city')

        labels = {
            'name' : '',
            'address' : '',
            'contact' : '',
            'email' : '',
            'website' : '',
            'city' : '',
        } 
        
        widgets = {
            'name' : forms.TextInput(attrs={'class':'form-control mb-3 fs-4', 'placeholder':'Enter venue name'}),
            'address' : forms.TextInput(attrs={'class':'form-control mb-3 fs-4', 'placeholder':'Enter venue address'}),
            'contact' : forms.TextInput(attrs={'class':'form-control mb-3 fs-4', 'placeholder':'Enter contact no.'}),
            'email' : forms.EmailInput(attrs={'class':'form-control mb-3 fs-4', 'placeholder':'Enter email address'}),
            'website' : forms.URLInput(attrs={'class':'form-control mb-3 fs-4', 'placeholder':'Enter website address'}),
            'city' : forms.Select(attrs={'class':'form-control mb-3 fs-4'}),
        } 
        
        def clean_email(self):
            email = self.cleaned_data.get("email")
            email_validate(email)
            return 
        
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['city'].empty_label = "Choose a city"
        
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ('name', 'poster', 'date', 'time' ,'venue', 'manager', 'description')
        
        labels = {
            'name' : '',
            'poster' : 'Choose your event poster',
            'date' : 'Select your event Date',
            'time' : 'Select event time',
            'venue' : 'Choose your venue',
            'manager' : 'Select your manager',
            'description' : '',
        }
        
        widgets = {
            'name' : forms.TextInput(attrs={'class' : 'form-control mb-3 fs-4', 'placeholder' : 'Enter event name'}),
            'poster' : forms.FileInput(attrs={'class' : 'form-control mb-3 fs-4 mt-2'}),
            'date' : forms.DateInput(attrs={'class' : 'form-control mb-3 fs-4'}),
            'time' : forms.TimeInput(attrs={'class' : 'form-control'}),
            'venue' : forms.Select(attrs={'class' : 'form-control mb-3 fs-4 mt-2'}),
            'manager' : forms.Select(attrs={'class' : 'form-control mb-3 fs-4 mt-2'}),
            'description' : forms.TextInput(attrs={'class' : 'form-control mb-3 fs-4', 'placeholder' : 'Enter your event description....'})
        }
        
        def __init__(self):
            self.fields['venue'].empty_label = "Select a Venue!"
            self.fields['manager'].empty_label = "Select a Manager!"
            
class LoginForm(forms.Form):
    username = forms.CharField(label="", widget=forms.TextInput(attrs={'class' : 'form-control mb-3 fs-5', 'placeholder' : 'Enter your username'}))
    password = forms.CharField(label="", widget=forms.PasswordInput(attrs={'class' : 'form-control mb-3 fs-5', 'placeholder' : 'Enter password'}))
    
class VenueAssignmentForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('venue', )
        labels = {
            'venue' : '',
        }        
        widgets = {
            'venue' : forms.Select(attrs={'class' : 'form-control mb-3 fs-4'})
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['venue'].empty_label = "Select a Venue!"