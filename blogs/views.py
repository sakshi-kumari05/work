from django.shortcuts import redirect, render, HttpResponse, get_object_or_404
from .models import Category, Blogs,About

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

    context = {
        'single_blog' : single_blog,
    }
    return render(request, 'blogs.html', context)
 