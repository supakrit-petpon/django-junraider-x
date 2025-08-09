from app_users.forms import ExtendedProfileForm, RegisterForm, UserProfileForm
from django.core.mail import EmailMessage
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponseRedirect
from django.shortcuts import render
from django.template.loader import render_to_string #render html แล้วเก็บเป็น string
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes


from app_users.models import CustomUser, UserFavoriteFood
from .utils.activation_token_generator import activation_token_generator

# Create your views here
def register(request: HttpRequest):
    # Post
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            #Register User(is_active = False)
            user: CustomUser = form.save(commit=False)
            user.is_active = False
            user.save()

            #Build email body HTML
            context = {
                "protocal" : request.scheme,
                "host": request.get_host(),
                "uidb64": urlsafe_base64_encode(force_bytes(user.id)),
                "token": activation_token_generator.make_token(user)
            }
            email_body = render_to_string("app_users/activate_email.html", context)

            #Send Email
            email = EmailMessage(
                to=[user.email], 
                subject="Activate Account หน่อยครับ", 
                body=email_body
            )
            email.send()

            #Redirect to thankyou page
            return HttpResponseRedirect(reverse('register_thankyou'))
    else:
        form = RegisterForm()
    # Get
    context = {'form': form}
    return render(request, "app_users/register.html", context)

def register_thankyou(request: HttpRequest):
    return render(request, "app_users/register_thankyou.html")

def activate(request: HttpRequest, uidb64: str, token: str):
    site_title = "Activate account เรียบร้อย"
    site_description = "คุณสามารถเข้าสู่ระบบได้เลย"
    is_valid = True

    # Decode user_id
    id = urlsafe_base64_decode(uidb64).decode()
    try:
        user: CustomUser = CustomUser.objects.get(id=id)
        if not activation_token_generator.check_token(user, token):
            raise Exception("Check token false")
        user.is_active = True
        user.save()
    except:
        print("Activate ไม่ผ่าน")
        site_title = "Activate account ไม่ได้"
        site_description = "ลิ้งอาจถูกใช้ไปแล้ว หรือหมดอายุ"
        is_valid = False

    context = {'title': site_title, 'description': site_description, 'is_valid': is_valid}
    return render(request, "app_users/activate.html", context)

@login_required #ป้องกันการยังไม่ได้ login
def dashboard(request: HttpRequest):
    favorite_foods_pivot = request.user.favorite_food_pivot_set.order_by("-level")
    context= {
        'favorite_foods_pivot': favorite_foods_pivot
    }
    return render(request, "app_users/dashboard.html", context)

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
            response =  HttpResponseRedirect(reverse('profile'))
            response.set_cookie("is_saved", "1")
            return response
    else:
        form = UserProfileForm(instance=user)
        try:
            extended_form = ExtendedProfileForm(instance=user.profile)
        except:
            extended_form = ExtendedProfileForm()
        

    #Get
    is_saved = request.COOKIES.get('is_saved') == "1"
    flash_msg = "บันทึกเรียบร้อย" if is_saved else None
    context = {'form' : form, 'extended_form': extended_form, 'flash_message': flash_msg}
    response = render(request, "app_users/profile.html", context)
    if is_saved:
        response.delete_cookie('is_saved')
    return response