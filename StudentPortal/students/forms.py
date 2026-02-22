from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Student


class StudentForm(forms.ModelForm):
    """Form for creating and updating student records."""

    class Meta:
        model = Student
        fields = [
            'first_name', 'last_name', 'email', 'roll_number',
            'gender', 'date_of_birth', 'phone', 'department',
            'year_of_study', 'address',
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'First Name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Last Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'Email Address'
            }),
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Roll Number'
            }),
            'gender': forms.Select(attrs={
                'class': 'form-select'
            }),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control', 'type': 'date'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Phone Number'
            }),
            'department': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Department'
            }),
            'year_of_study': forms.NumberInput(attrs={
                'class': 'form-control', 'min': 1, 'max': 6,
                'placeholder': 'Year of Study'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Address'
            }),
        }

    def clean_year_of_study(self):
        year = self.cleaned_data.get('year_of_study')
        if year and (year < 1 or year > 6):
            raise forms.ValidationError("Year of study must be between 1 and 6.")
        return year


class RegistrationForm(UserCreationForm):
    """Extended user registration form with email."""

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control', 'placeholder': 'Email Address'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Username'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Confirm Password'
        })

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
