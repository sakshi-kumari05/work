from django import forms 
from django.forms import ModelForm
from blogs.models import Category,Blogs
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'



class BlogPostForm(forms.ModelForm):
    class Meta:
        model = Blogs
        exclude = ['slug', 'author']

class AddUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name',  'is_active',  'is_staff', 'is_superuser', 'groups', 'user_permissions')

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields =  fields = ('username', 'email', 'first_name', 'last_name',  'is_active',  'is_staff', 'is_superuser', 'groups', 'user_permissions')









