from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']

    def save(selfs, commit=True):
        user = super().save(commit=False)
        user.email = selfs.cleaned_data['email']
        if commit:
            user.save()
        return user