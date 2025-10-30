from django.contrib import admin
from django.contrib.sessions.models import Session
from .models import category,Post,AboutUs

# Register your models here.
admin.site.register(category)
admin.site.register(Post)
admin.site.register(AboutUs)
admin.site.register(Session)  # registering Session model from admin site