from django import forms
from .models import District
from services.models import Services

class DistrictForm(forms.ModelForm):
    class Meta:
        model = District
        fields = ["district_name"]  # Add other fields if needed


class AdminLoginForm(forms.Form):
    username = forms.CharField(label="Username", max_length=50, widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={'class': 'form-control'}))



class DistrictForm(forms.ModelForm):
    class Meta:
        model = District
        fields = ["district_name"]  # Add other fields if needed


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Services
        fields = ['title', 'service_type' ,'price', 'description', 'image', 'priority']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }


class AddServiceForm(forms.ModelForm):
    class Meta:
        model = Services
        fields = ['title', 'service_type', 'price', 'description', 'image', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter service title',
            }),
            'service_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Brief description (max 50 chars)',
                'rows': 3
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
            'priority': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter priority (e.g., 1 for highest)',
            }),
        }


