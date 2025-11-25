from django.db import models

# Create your models here.
class Category(models.Model):
    name= models.CharField(max_length=200)
    description= models.SlugField()
class Menu(models.Model):
    name=models.CharField(max_length=200)
    price=models.DecimalField(max_digits=6, decimal_places=2)
    category= models.ForeignKey("category", on_delete=models.PROTECT)

class Book(models.Model):
    first_name=models.CharField(max_length=200)
    reservation_date=models.DateField()
    reservation_slot=models.SmallIntegerField(default=10)
    def __str__(self):
        return self.first_name
        