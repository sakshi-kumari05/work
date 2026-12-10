from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from blogs.models import Category, Blogs
from django.contrib.auth.decorators import login_required
from .forms import CategoryForm, BlogPostForm, AddUserForm, UserUpdateForm
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User

# Create your views here.
@login_required(login_url='login')
def dashboard(request):
    category_count = Category.objects.all().count()
    blogs_count = Blogs.objects.all().count

    context = {
        'category_count' :  category_count,
        'blogs_count' : blogs_count

    }

    return render (request, 'dashboard.html', context)

def category(request):
    return render(request, 'category.html')

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('category')
    else:
     form = CategoryForm()


    context = {
       'form' : form,
    }

    return render(request, 'add_category.html', context)

def edit_category(request, id):
    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category')

    else:
        form = CategoryForm(instance=category)


    context = {
           'form' : form,
        }


    return render(request, 'edit_category.html', context)


def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('category')


def posts(request):
    posts = Blogs.objects.all()

    context = {
        'posts': posts,
    }
    return render(request, 'posts.html', context)

def add_post(request):
     if request.method == 'POST':
         form =  BlogPostForm(request.POST, request.FILES)
         if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            title = form.cleaned_data.get('title')
            post.slug = slugify(title) + '-' + str(post.id)
            post.save()
            return redirect('posts')
     else:     
            form = BlogPostForm()

     context = {
         'form' : form,
     }
     return render(request, 'add_post.html', context)


def edit_post(request, pk):
    post = get_object_or_404(Blogs, pk=pk)

    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save()
            title = form.cleaned_data.get('title')
            post.slug = slugify(title) + '-' + str(post.id)
            post.save()
            return redirect('posts')
       
    

    form = BlogPostForm(instance=post)
    context = {
             'form' : form,
             'post' : post,
         }
    return render(request, 'edit_post.html', context)


def delete_post(request, pk):
    post = get_object_or_404(Blogs, pk=pk)
    post.delete()
    return redirect('posts')

def users(request):
    users = User.objects.all()

    context = {
        'users' : users,
    }

    return render(request, 'users.html', context)


def add_user(request):
    if request.method == 'POST':
        form = AddUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users')
    else:
         form = AddUserForm()

    
    context = {
        'form' : form,
    }

    return render(request, 'add_user.html',context)

def edit_user(request, pk):

    user = get_object_or_404(User, pk=pk)

    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('users')
        else:
            print(form.errors)

    form = UserUpdateForm(instance=user)


    context = {
            'form' : form,
            'user' : user,
        }
    return render(request, 'edit_user.html', context)

def delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)

    # login user not delete your own account
    if request.user == user:
        messages.error(request, 'You Cannot Delete Your Account')
        return redirect('users')

    if user.is_superuser:
            messages.error(request, 'superuser Cannot be  Delete')
            return redirect('users')
    

    user.delete()
    messages.success(request, 'Account Delete Sucessfully')
    return redirect('users')

    


    



