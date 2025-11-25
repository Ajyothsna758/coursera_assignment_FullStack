# Project scope
1. Connect the Little Lemon restaurant back-end to MySQL
2. Set up a Little Lemon restaurant booking API (simple form processing can be done with Django and model data can be added and modified. This data can then be converted into a JSON object which is a more web-friendly data format)
3. Display the Little Lemon restaurant’s available booking times
### Booking form:
- http://127.0.0.1:8000/book
- do all below things using JavaScript
  - need to show calender for reservation_date field
  - disable already booking times in restaurant_slot dropdown for specific date
  - show all bookings (name-timeSlot) in form (read-only) after selecting date
### all reservations
- http://127.0.0.1:8000/reservations
- display all bookings in json format
