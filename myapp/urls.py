from django.urls import path
from . import views
urlpatterns=[
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("menu/", views.menu, name="menu"),
    path("menu/<int:pk>/", views.single_menu, name="menu-detail"),
    path("book/", views.book, name="book"),
    path("reservations/", views.reservation, name="reservations"),
    path("bookings/", views.bookings, name="bookings"),    
]