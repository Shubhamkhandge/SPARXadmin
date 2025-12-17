from django.urls import path
from . import views  # make sure views.py exists

urlpatterns = [
    # Home Page
    path('', views.home, name='home'),  

    path('profile/userprofile/', views.userprofile, name='userprofile'),  
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    # Widgets Page
    path('widgets/', views.widgets, name='widgets'),
    path('chats/messages/', views.messages, name='messages'),
    path('chats/conversations/', views.conversations, name='conversations'),

    path('forms/formwidget/', views.formwidget, name='formwidget'),
]
