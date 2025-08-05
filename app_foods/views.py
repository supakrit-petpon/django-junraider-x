from django.shortcuts import render
from django.http.response import HttpResponse
from datetime import datetime
from .models import Food

#Mockup Data for test
# all_foods = [
#     {
#         'id': 1, 'title': 'Dark Choco Premium', 'price': 4990, 'is_premium': True,
#         'promotion_end_at': datetime(2022, 2, 28)
#      },
#     {
#         'id': 2, 'title': 'Red Spicy', 'price': 3490, 'is_premium': False,
#         'promotion_end_at': datetime(2022, 2, 15)
#     },
#     {
#         'id': 3, 'title': 'Blue Glacier', 'price': 3490, 'is_premium': False,
#         'promotion_end_at': datetime(2022, 2, 15)
#     },
# ]

# Create your views here.
def foods(request):
    all_foods = Food.objects.order_by('-is_premium')
    context = {'foods': all_foods}
    return render(request, 'app_foods/foods.html', context)

def food(request, food_id):
    one_food = None
    try:
        one_food = Food.objects.get(id=food_id)
    except:
        print('หาไม่เจอ หรือเธอไม่มี')
    context = {'food': one_food}
    return render(request, 'app_foods/food.html', context)