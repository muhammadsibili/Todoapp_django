from django import forms
from django.contrib.auth.models import User
from todoapp.models import Todo


class UserRegisterform(forms.ModelForm):
    class Meta:
        model=User
        fields=["username","email","password"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter Username"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Enter Email"}),
            "password": forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Enter Password"}),
        }
class UserLoginForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["username","password"]

class TodoForm(forms.ModelForm):
    class Meta:
        model=Todo
        fields=['title','content','due_date']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control','placeholder':"enter title"}),
            'content':forms.Textarea(attrs={'class':'form-control','placeholder':"enter content"}),
            'due_date':forms.DateInput(attrs={'class':'form-control','type':'date','placeholder':"enter the date"}),
        }

class TodoEditForm(forms.ModelForm):
    class Meta:
        model=Todo
        fields=['title','content','due_date','status']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control','placeholder':"enter title"}),
            'content':forms.Textarea(attrs={'class':'form-control','placeholder':"enter content"}),
            'due_date':forms.DateInput(attrs={'class':'form-control','type':'date','placeholder':"enter the date"}),
            'status':forms.Select(attrs={'class':'form-select'}),
        }




        