from django.contrib import admin

# Register your models here.
from .models import Category, Menu, Book
admin.site.register(Category)
admin.site.register(Menu)
admin.site.register(Book)