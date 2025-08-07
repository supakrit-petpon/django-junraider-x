from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    address = models.TextField(default="")
    phone = models.CharField(max_length=10, default="")
    
    #relation with user(django ให้มา)
    user = models.OneToOneField(User, on_delete=models.CASCADE)