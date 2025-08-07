from django.db import models
from django.contrib.auth.models import User, AbstractUser

#สร้าง Custom User 
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)

# Create your models here.
class Profile(models.Model):
    address = models.TextField(default="")
    phone = models.CharField(max_length=10, default="")
    
    #relation with user(django ให้มา)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)