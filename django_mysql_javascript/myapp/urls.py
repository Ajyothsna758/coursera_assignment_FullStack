from django.urls import path
from . import views
urlpatterns=[
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("book/",views.book, name="book"),
    path("reservations/", views.reservations, name="booking"),
    path("bookings/",views.bookings, name="bookings"),
]