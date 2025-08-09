from django.db import models
from django.contrib.auth.models import User, AbstractUser

#สร้าง Custom User 
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)

    #สร้างทางข้ามจาก User ไปหา Food โดยตรงผ่าน Composite entity
    favorite_food_set = models.ManyToManyField(to="app_foods.Food",
                                               through="app_users.UserFavoriteFood",
                                               related_name="favorited_user_set" #ทางข้ามจาก Food มาหา User
                                               )

# Create your models here.
class Profile(models.Model):
    address = models.TextField(default="")
    phone = models.CharField(max_length=10, default="")
    
    #relation with user(django ให้มา)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

#Custom Composite Entity
class UserFavoriteFood(models.Model):
    LEVELS = [
        (1, "ชอบ"),
        (2, "ชอบมาก"),
        (3, "ชอบโคตรๆ"),
    ]
    level = models.SmallIntegerField(choices=LEVELS, default=1)
    user = models.ForeignKey("app_users.CustomUser", 
                             on_delete=models.CASCADE,
                             related_name="favorite_food_pivot_set"
                             )
    food = models.ForeignKey("app_foods.Food",
                             on_delete=models.CASCADE,
                             related_name="favorite_user_pivot_set"
                             )
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "food"], #จาก field ด้านบน
                name="unique_user_food"
            )
        ]
    
    def level_label(self):
        selected_level = [l for l in self.LEVELS if l[0] == self.level][0]
        return selected_level[1] #(3, "ชอบโคตรๆ")