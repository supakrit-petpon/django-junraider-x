from django.urls import path
from . import views

urlpatterns = [
    path('', views.foods, name='foods'),
    path('<int:food_id>', views.food, name='food'),
    path('<int:food_id>/favorite', views.favorite_food, name='favorite_food')
]