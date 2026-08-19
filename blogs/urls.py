from django.urls import path
from .import views

urlpatterns = [
    path('', views.home, name='home'),
     path('category/<int:category_id>/', views.posts_by_category, name='posts_by_category'),
     path('blogs/search/', views.search, name='search'),
     path('blogs/<slug:slug>/', views.blogs, name='blogs'),
     path('register/', views.register, name ='register'),
     path('login/', views.login, name ='login'),
     path('logout/', views.logout, name ='logout'),
    

]
