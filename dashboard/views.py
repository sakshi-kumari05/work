from django.shortcuts import get_object_or_404, redirect, render
from blogs.models import Category, Blogs
from django.contrib.auth.decorators import login_required
from .forms import CategoryForm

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

