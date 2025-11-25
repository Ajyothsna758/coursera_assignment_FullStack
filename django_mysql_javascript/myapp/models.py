from django.db import models

# Create your models here.
class Jobs(models.Model):
    name= models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=6, decimal_places=2)
    def __str__(self):
        return self.name

class Booking(models.Model):
    name= models.CharField(max_length=100)
    age=models.IntegerField()
    members= models.IntegerField()
    available= models.BooleanField()
    reservation_date= models.DateField(auto_now=True)
    reservation_slot= models.SmallIntegerField(default=10)
    
        