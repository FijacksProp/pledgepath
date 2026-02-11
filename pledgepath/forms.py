from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone

from .models import Pledge


class PledgeForm(forms.ModelForm):
    class Meta:
        model = Pledge
        fields = ['title', 'promise', 'target_date']
        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-input',
                    'placeholder': 'Name your pledge',
                    'maxlength': '120',
                }
            ),
            'promise': forms.Textarea(
                attrs={
                    'class': 'form-textarea',
                    'placeholder': 'Write the promise you will unlock in the future...',
                    'rows': 4,
                    'maxlength': '2000',
                }
            ),
            'target_date': forms.DateInput(
                attrs={'class': 'form-input', 'type': 'date'}
            ),
        }

    def clean_target_date(self):
        target_date = self.cleaned_data['target_date']
        if target_date <= timezone.localdate():
            raise forms.ValidationError('Pick a future date for your pledge.')
        return target_date


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(
                attrs={'class': 'form-input', 'placeholder': 'Choose a username'}
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update(
            {'class': 'form-input', 'placeholder': 'Create a password'}
        )
        self.fields['password2'].widget.attrs.update(
            {'class': 'form-input', 'placeholder': 'Confirm your password'}
        )


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update(
            {'class': 'form-input', 'placeholder': 'Username'}
        )
        self.fields['password'].widget.attrs.update(
            {'class': 'form-input', 'placeholder': 'Password'}
        )
