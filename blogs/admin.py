from django.contrib import admin
from .models import Category,Blogs,Comment,About,SocialLink

# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'category_name', 'created_at', 'updated_at')
    search_fields = ('category_name',) 
admin.site.register(Category, CategoryAdmin)

@admin.register(Blogs)
class BlogsAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'author' , 'is_featured')
    list_editable =('status', 'is_featured')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'category__category_name', 'status')

@admin.register(Comment) 
class CommentAdmin(admin.ModelAdmin) :
    list_display = ('user', 'blog', 'comment', 'created_at', 'updated_at')  

@admin.register(About) 
class AboutAdmin(admin.ModelAdmin) :
    list_display = ('about_heading', 'about_description','created_at', 'updated_at') 

    def has_add_permission(self, request):
        count = About.objects.all().count()
        if count == 0:
            return True
        return False
        

@admin.register(SocialLink)
class SocialLink(admin.ModelAdmin):
    list_display = ('platform', 'created_at', 'updated_at')
   





  







  





    

