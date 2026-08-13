from .models import Category,SocialLink

def get_categories(request):
    categories = Category.objects.all()
    return dict(categories=categories)

def get_SocialLinks(request):
    SocialLinks = SocialLink.objects.all()
    return dict(SocialLinks=SocialLinks)