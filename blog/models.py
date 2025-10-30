from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User

# Create your models here.
class category(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Post(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField()
    img_url=models.ImageField(null=True,upload_to='post/images')
    created_at=models.DateTimeField(auto_now_add=True)
    slug=models.SlugField(unique=True,blank=True)
    category=models.ForeignKey(category,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    is_published=models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        self.slug=slugify(self.title)
        super().save(*args, **kwargs)
        
    @property
    def formatted_img_url(self):
        if self.img_url:
            return self.img_url.url
        return "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ac/No_image_available.svg/450px-No_image_available.svg.png"
    
    

    def __str__(self):
        return self.title
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
    

class AboutUs(models.Model):
    content = models.TextField()

    
