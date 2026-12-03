# blog\urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacts/', views.contacts, name='contacts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path(
        'profile/password/',
        views.PasswordChangeView.as_view(),
        name='password_change'
    ),
    path('about_site/', views.about_site, name='about_site'),
    path('about_author/', views.about_author, name='about_author'),
    path('policies/', views.policies, name='policies'),
    path('search/', views.search, name='search'),                      # Página de pesquisa
]
