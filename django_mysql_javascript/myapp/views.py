from django.shortcuts import render
import datetime
from django.core import serializers
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse

# Create your views here.
from .models import Booking
from .forms import BookingForm

def book(request):
    form= BookingForm()
    if request.method=="POST":
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context={"form":form}
    return render(request, "book.html", context)   

def reservations(request):
    # date= request.GET.get("date", datetime.date())
    date = datetime.date.today()
    bookings= Booking.objects.all()
    booking_json= serializers.serialize("json", bookings)
    return render(request, "booking.html", {"bookings":booking_json, "booking_table": bookings})
    
def home(request):
    return render(request, "home.html")     

def about(request):
    return render(request, "about.html")   

# you connected a model and built a form to accept reservation details from an end-user on the Little Lemon website. In this exercise, you must use JavaScript to perform the following actions:
# Create new bookings and refresh current bookings
# Refresh bookings for a date when the date is changed
# Dynamically process available time slots
@csrf_exempt
def bookings(request):
    if request.method=="POST":
        data= json.load(request)
        exist= Booking.objects.filter(reservation_date=data["reservation_date"]).filter(reservation_slot=data['reservation_slot']).exists()
        if not exist:
            booking=Booking(
                name=data["name"],
                age=data["age"],
                available=data["available"],
                members=data["members"],
                reservation_date= data["reservation_date"],
                reservation_slot=data["reservation_slot"]
            )
            booking.save()   
        else:
            return HttpResponse("{'error':1}",content_type='application/json')
        date= request.GET.get('date',datetime.date.today())
        bookings= Booking.objects.all().filter(reservation_date=date)
        booking_json= serializers.serialize('json', bookings)
        return HttpResponse(booking_json, content_type='application/json')



                 
