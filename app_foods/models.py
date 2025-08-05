from django.db import models

# Create your models here.
class Food(models.Model):
    title = models.CharField(max_length=60)
    price = models.IntegerField()
    special_price = models.IntegerField(null=True, blank=True) #blank ใช้กับหน้า admin บอกว่าไม่ต้องใส่ก็ได้
    is_premium = models.BooleanField(default=False)
    promotion_end_at = models.DateTimeField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    #ผูกรูปภาพโดย url แบบ static(วิธีแบบง่ายสุด แต่ไม่เหมาะใช้จริง)
    image_relative_url = models.CharField(max_length=50, null=True, blank=True)

    #เอาไว้แสดงในหน้า admin เวลาเป็น choice ในหน้าเพิ่ม แก้ไข หรือแสดง object
    def __str__(self) -> str:
        return '{} (id={})'.format(self.title, self.id)