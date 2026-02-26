from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "register_number", "email")
        labels = {
            "register_number": "Register number",
            "email": "College mail ID",
        }
        widgets = {
            "register_number": forms.TextInput(attrs={
                "placeholder": "e.g. 921421104088",
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "yourname@tce.edu",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].required = True
        self.fields["register_number"].required = True
