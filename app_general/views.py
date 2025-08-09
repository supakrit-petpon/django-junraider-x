from datetime import datetime, timedelta
from django.http import HttpRequest
from django.shortcuts import render
from django.http.response import HttpResponseRedirect
from django.urls import reverse #แปลง url ที่เป็นชื่อให้เป็น url จริงๆ
from app_general.forms import SubscriptionModelForm
from django.core.exceptions import PermissionDenied

# Create your views here.
def home(request: HttpRequest):
    return render(request, 'app_general/home.html')

def about(request: HttpRequest):
    #การบล็อคถ้าไม่ใช่ superuser
    # if not request.user.is_superuser:
    #     raise  PermissionDenied()
    return render(request, 'app_general/about.html')

def subscription(request: HttpRequest):
    if request.method == 'POST':
        form = SubscriptionModelForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('subscription_thankyou'))
    else:
        form = SubscriptionModelForm()
    context = {'form': form}
    return render(request, 'app_general/subscription_form.html', context)

def subscription_thankyou(request: HttpRequest):
    return render(request, 'app_general/subscription_thankyou.html')

def change_theme(request: HttpRequest):
    referer = request.headers.get("referer")
    if referer is not None:
        response = HttpResponseRedirect(referer)
    else:
        response = HttpResponseRedirect(reverse('home'))
    theme = request.GET.get("theme")
    #Change Theme
    if theme == 'dark':
        expired_dare = datetime.now() + timedelta(days=365)
        response.set_cookie("theme", "dark", expires=expired_dare)
    else:
        response.delete_cookie("theme")

    return response