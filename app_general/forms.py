from django import forms
from app_foods.models import Food
from .models import Subcription

#ข้อมูลจะสัมพันธ์กันกับ model ที่ใช้เพื่อเพิ่มขึ้นฐานข้อมูล

#สร้าง Custom Checkbox จาก ModelMultipleChoiceField
class FoodMultipleChoiceField(forms.ModelMultipleChoiceField):
    def label_from_instance(self, obj):
        return obj.title

#form แบบดีปานกลาง
# class SubscriptionForm(forms.Form):
#     name = forms.CharField(max_length=60, required=True, label='ชื่อ-นามสกุล')
#     email = forms.EmailField(max_length=320, required=True, label='อีเมล')
#     food_set = FoodMultipleChoiceField(
#         required=True,
#         queryset=Food.objects.order_by('-is_premium'),
#         label='เมนูที่สนใจ',
#         widget=forms.CheckboxSelectMultiple
#     )
#     accepted = forms.BooleanField(required=True, label='ข้อความยาวๆที่หลายคนเคยเจอ อาจไม่ต้องอ่านแต่กดยอมรับเลย')

 
class SubscriptionModelForm(forms.ModelForm):
    food_set = FoodMultipleChoiceField(
        required=True,
        queryset=Food.objects.order_by('-is_premium'),
        label='เมนูที่สนใจ',
        widget=forms.CheckboxSelectMultiple
    )
    accepted = forms.BooleanField(required=True, label='ข้อความยาวๆที่หลายคนเคยเจอ อาจไม่ต้องอ่านแต่กดยอมรับเลย')
    class Meta:
        model = Subcription
        fields = ['name', 'email', 'food_set', 'accepted']
        labels = {
            'name': 'ชื่อ-นามสกุล',
            'email': 'อีเมล',
            'food_set': 'เมนูที่สนใจ'
        }

