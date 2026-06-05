from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed, name='feed'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('post/new/', views.create_post, name='create_post'),
    path('post/<int:pk>/delete/', views.delete_post, name='delete_post'),
    path('profile/<str:username>/', views.profile, name='profile'),
]
