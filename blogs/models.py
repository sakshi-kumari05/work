from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
     return self.category_name
    
STATUS_CHOICES = [
    ('Draft', 'Draft'),
    ('Published','Published')
]


class Blogs(models.Model) :
    title = models.CharField(max_length=50) 
    slug = models.SlugField(unique=True, blank=True) 
    category = models.ForeignKey(Category, on_delete=models.CASCADE) 
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    is_featured = models.BooleanField()
    featured_image = models.ImageField(upload_to = 'uploads/%Y-%m-%d')
    blog_body = models.TextField(max_length=1500)
    short_description = models.CharField(max_length=500)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Blogs'

    def __str__(self):
        return self.title

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    blog = models.ForeignKey(Blogs, on_delete=models.CASCADE)
    comment = models.CharField(max_length=300)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.comment
    
class About(models.Model) :
    about_heading = models.CharField(max_length=20)
    about_description = models.CharField(max_length=300)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

    def __str__(self):
        return self.about_heading

class SocialLink(models.Model) :
    platform = models.CharField(max_length=50)   
    link = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

    def __str__(self):
        return self.platform

    
        
    

