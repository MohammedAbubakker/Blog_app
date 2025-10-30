from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views
from .views import CategoryViewSet, PostViewSet, ContactViewSet, AboutUsViewSet

app_name='blog'

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'posts', PostViewSet)
router.register(r'contacts', ContactViewSet)
router.register(r'about', AboutUsViewSet)


urlpatterns=[
    path('api/', include(router.urls)),

    path("",views.index,name='index'),

    path("post/<str:slug>",views.detail,name='detail'),


    path('contact',views.contact,name='contact'),

    path('about',views.about,name='about'),

    path('register',views.register,name='register'),

    path('login',views.login,name='login'),

    path('dashboard',views.dashboard,name='dashboard'),

    path('logout',views.logout,name='logout'),

    path('forgot_password',views.forgot_password,name='forgot_password'),

    path('reset_password/<uidb64>/<token>',views.reset_password,name='reset_password'),

    path('new_post',views.new_post,name='new_post'),

    path('edit_post/<int:post_id>',views.edit_post,name='edit_post'),

     path('delete_post/<int:post_id>',views.delete_post,name='delete_post'),

      path('publish_post/<int:post_id>',views.publish_post,name='publish_post'),



] 