from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render, HttpResponse, get_object_or_404
from .models import Category, Blogs, About, Comment 
from django.db.models import Q
from .forms import Registrationform
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth 

# Create your views here.
def home(request):
    featured_posts = Blogs.objects.filter(is_featured=True, status ='Published')
    posts = Blogs.objects.filter(is_featured=False, status ='Published')

    try:
        about = About.objects.get()
    except:
        about = None    
    

    context = {
        'featured_posts': featured_posts,
        'posts': posts,
        

    }

    return render(request, "home.html", context)

def posts_by_category(request, category_id):
    posts = Blogs.objects.filter(status='Published', category=category_id)


    category =  get_object_or_404(Category, pk = category_id )

    #try:
     #   category = Category.objects.get(pk=category_id) 
    #except:
     #   return redirect('home')    

    context = {
        'posts': posts,
        'category': category, 
    }

    return render(request, 'posts_by_category.html', context)

def blogs(request, slug):
    single_blog =  get_object_or_404(Blogs, slug=slug,status='Published')

    if request.method == 'POST':
        comment = Comment()
        comment.user = request.user
        comment.blog = single_blog 
        comment.comments = request.POST['comment']
        comment.save()
        return HttpResponseRedirect(request.path_info)

    comments = Comment.objects.filter(blog=single_blog)

    context = {
        'single_blog' : single_blog,
        'comments': comments,
    }
    return render(request, 'blogs.html', context)

def search(request):

    keyword = request.GET.get('keyword')
    blogs = Blogs.objects.filter(Q(title__icontains =  keyword)  | Q(short_description__icontains = keyword)| Q(blog_body__icontains= keyword),  status ='Published')

    context = {
        'blogs': blogs,
        'keyword': keyword,
    }
    return render(request, 'search.html', context)

def register(request): 
    if request.method == 'POST':
        form = Registrationform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else: 
        form = Registrationform()


    context = {
        'form' : form,
    }

    return render(request, "registration/register.html", context)


def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = auth.authenticate(request, username=username, password=password)

            if user is not None:
                auth.login(request, user)
                return redirect('home')

    else:
        form = AuthenticationForm()
   


    context = {
            'form' : form,
        }

    return render(request, "registration/login.html", context)

def logout(request):
    auth.logout(request)
    return redirect('login')
 