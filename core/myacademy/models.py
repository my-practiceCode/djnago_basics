from django.db import models

# Create your models here.

class student(models.Model):
    # roll_no = models.AutoField()
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    address = models.TextField(null=True,blank=True)



class Car(models.Model):
    carname = models.CharField(max_length=100)
    speed = models.IntegerField(default=50)

    def __str__(self) -> str:
        return self.carname
    

"""
signals

1-pre_save
2-post_save
3-pre_delete
4-post_delete

"""

from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save,sender=Car)
def call_car_api(sender,instance,**kwargs):
    print("object created")
