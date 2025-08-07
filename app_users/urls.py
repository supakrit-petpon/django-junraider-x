from django.urls import path, include
from . import views


urlpatterns = [
    path('', include('django.contrib.auth.urls')),
    path('register', views.register, name='register'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('profile', views.profile, name='profile'),
    path('change-password', views.PasswordChangeView.as_view(), name='password_change'),
    path('change-password-done', views.password_change_done, name='password_change_done'),
]