from django.urls import path, include
from . import views


urlpatterns = [
    path('', include('django.contrib.auth.urls')),
    path('register', views.register, name='register'),
    path('register/thankyou', views.register_thankyou, name='register_thankyou'),
    path('activate/<str:uidb64>/<str:token>', views.activate, name='activate'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('profile', views.profile, name='profile'),
]