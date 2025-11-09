from django import forms
from django.contrib.auth.models import User
from.models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model=Contact
        fields=['name','email','phone','profile_pic']
        widgets = {
            'name':forms.TextInput(attrs={'class':'form-control','placeholder':'user name'}),
            'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'Email Address'}),
            'phone':forms.TextInput(attrs={'class':'form-control','placeholder':'Phone Number'}),
            'profile_pic':forms.FileInput(attrs={'class':'form-control'}),
        }

class UserRegisterForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["username","password","email"]

        widgets={
            'username':forms.TextInput(attrs={'class':'form-control'}),
            'password':forms.PasswordInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'}),
        }


class UserLoginForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))


class UpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields=["username","email"]

        widgets={
            'username':forms.TextInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'}),
        }
