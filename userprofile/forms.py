from django.contrib.auth.forms import AuthenticationForm, UsernameField
from django import forms 

class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(UserLoginForm, self).__init__(*args, **kwargs)

    username = UsernameField(widget=forms.TextInput(
        attrs={'class': 'py-4 px-4 border border-gray-200 rounded-xl'}
    ))

    password = forms.CharField(widget=forms.PasswordInput(
        attrs={'class': 'py-4 px-4 border border-gray-200 rounded-xl'}
    ))