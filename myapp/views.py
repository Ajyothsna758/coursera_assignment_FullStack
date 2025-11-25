from django.shortcuts import render, get_object_or_404, redirect
from .models import Menu, Category, Book
from .forms import BookForm
from datetime import datetime
from django.core import serializers
from django.views.decorators.csrf import csrf_exempt
import json
from django.http import HttpResponse, JsonResponse
from django.contrib import messages



# Create your views here.
def home(request):
    return render(request, "home.html")
def about(request):
    return render(request, "about.html")

def menu(request):
    items= Menu.objects.select_related("category").all()
    return render(request, "menu.html", {"menu": items})

def single_menu(request, pk):
    item= get_object_or_404(Menu, pk=pk)
    return render(request, "single_menu.html", {"item": item})

def book(request):
    form= BookForm()
    if request.method=="POST":
        form=BookForm(request.POST)
        if form.is_valid():
            form.save()            
    return render(request, "book.html", {"form":form})


def reservation(request):
    date=request.GET.get("date", datetime.today().date())
    bookings=Book.objects.all()
    bookings_json= serializers.serialize('json',bookings)
    # bookings_data={"booking":bookings}
    return render(request, "reservations.html", {"bookings": bookings_json})
    

# to display date based bookings in http://127.0.0.1:8000/book/
@csrf_exempt
def bookings(request):
    if request.method=="POST":
        data= json.load(request)
        exist=(Book.objects.filter(reservation_date=data["reservation_date"])
               .filter(reservation_slot=data["reservation_slot"])).exists()
        
        if not exist:
            booking= Book(
                first_name=data["first_name"],
                reservation_date= data["reservation_date"],
                reservation_slot= data["reservation_slot"]
            )
            booking.save()
        else:
            return HttpResponse("{'error':1}", content_type="application/json")   
    date= request.GET.get("date", datetime.today().date())
    bookings= Book.objects.all().filter(reservation_date= date)
    booking_json= serializers.serialize("json", bookings)
    return HttpResponse(booking_json, content_type="application/json")

# another code for above bookings
# def bookings_api(request):
#     date_str = request.GET.get('date')
#     if not date_str:
#         return JsonResponse({'error': 'Date parameter is required'}, status=400)

#     try:
#         date = parse_date(date_str)
#         if not date:
#             return JsonResponse({'error': 'Invalid date format'}, status=400)
#     except Exception:
#         return JsonResponse({'error': 'Invalid date'}, status=400)

#     bookings = Booking.objects.filter(reservation_date=date)
#     data = []
#     for booking in bookings:
#         data.append({
#             'model': 'restaurant.booking',
#             'pk': booking.pk,
#             'fields': {
#                 'first_name': booking.first_name,
#                 'reservation_date': str(booking.reservation_date),
#                 'reservation_slot': booking.reservation_slot,
#             }
#         })
#     return JsonResponse(data, safe=False)
            
