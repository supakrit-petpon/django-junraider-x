from django.http import HttpRequest, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from app_users.forms import ExtendedProfileForm, RegisterForm, UserProfileForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

# Create your views here.
def register(request: HttpRequest):
    # Post
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return HttpResponseRedirect(reverse('home'))
    else:
        form = RegisterForm()
    # Get
    context = {'form': form}
    return render(request, "app_users/register.html", context)

@login_required #ป้องกันการยังไม่ได้ login
def dashboard(request: HttpRequest):
    return render(request, "app_users/dashboard.html")

@login_required
def profile(request: HttpRequest):
    user = request.user
    #Post
    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=user)
        is_new_profile = False
        try:
            # Update User, Profile
            extended_form = ExtendedProfileForm(request.POST, instance=user.profile) #Instance Load ข้อมูลนั้นเข้ามาใน Model ใช้กับการ Update
        except:
            # Create Profile
            extended_form = ExtendedProfileForm(request.POST)
            is_new_profile = True

        if form.is_valid() and extended_form.is_valid():
            form.save()
            # Create Profile
            if is_new_profile:
                profile = extended_form.save(commit=False)
                profile.user = user
                profile.save()
            else: 
            # Update User, Profile
                extended_form.save()
            return HttpResponseRedirect(reverse('profile'))
    else:
        form = UserProfileForm(instance=user)
        try:
            extended_form = ExtendedProfileForm(instance=user.profile)
        except:
            extended_form = ExtendedProfileForm()
        

    #Get
    context = {'form' : form, 'extended_form': extended_form}
    return render(request, "app_users/profile.html", context)
