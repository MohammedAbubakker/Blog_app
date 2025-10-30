from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import Post, category

class ContactForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100,required=True)
    email = forms.EmailField(label='Email',required=True)
    message = forms.CharField(label='Message',required=True)

class RegisterForm(forms.ModelForm):
    username=forms.CharField(label='Username',max_length=100,required=True)
    email=forms.EmailField(label='Email',required=True)
    password=forms.CharField(label='Password',widget=forms.PasswordInput,required=True)
    password_confirm=forms.CharField(label='Confirm Password',widget=forms.PasswordInput,required=True)

    class Meta:
        model=User
        fields=['username','email','password']

    def clean(self):
        cleaned_data=super().clean()
        password=cleaned_data.get('password')
        password_confirm=cleaned_data.get('password_confirm')

        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Passwords do not match")

        return cleaned_data

class LoginForm(forms.Form):
    username = forms.CharField(label='Username', max_length=100, required=True)
    password = forms.CharField(label='Password', max_length=100, required=True, widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if user is None:
                raise forms.ValidationError("Invalid username or password")
            elif not user.is_active:
                raise forms.ValidationError("This account is inactive.")
        return cleaned_data

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(label='Email', required=True)

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')

        if not User.objects.filter(email=email).exists():
            raise forms.ValidationError("No user is registered with this email address.")

        return cleaned_data

class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(label='New Password', min_length=8, required=True)
    confirm_password = forms.CharField(label='Confirm Password', min_length=8, required=True)

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')

        if new_password and confirm_password and new_password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data
    
class PostForm(forms.ModelForm):
    title=forms.CharField(label='Title', max_length=200, required=True)
    content=forms.CharField(label='Content', required=True)
    category=forms.ModelChoiceField(label='Category', required=True, queryset=category.objects.all())
    img_url=forms.ImageField(label='Image', required=False)
    class Meta:
        model=Post
        fields=['title','content','category', 'img_url']
    
    def clean(self):
        cleaned_data=super().clean()
        title=cleaned_data.get('title')
        content=cleaned_data.get('content')

        if title and len(title)<5:
            raise forms.ValidationError("Title must be at least 5 characters long.")
        if content and len(content)<10:
            raise forms.ValidationError("Content must be at least 10 characters long.")

        return cleaned_data
    
    def save(self, commit = ...):
        return super().save(commit)

        if cleaned_data.get('img_url'):
            post.img_url=cleaned_data.get('img_url')
        else:
            img_url="https://upload.wikimedia.org/wikipedia/commons/thumb/a/ac/No_image_available.svg/450px-No_image_available.svg.png"
            post.img_url=img_url



        if commit:
            post.save()
        return post
                
