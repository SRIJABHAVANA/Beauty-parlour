from django.shortcuts import redirect, render

from .forms import BookingForm
from .models import Booking


def home(request):
    return render(request, "bookings/home.html")


def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            return redirect("booking_success", booking_id=booking.id)
    else:
        form = BookingForm()
        selected_service = request.GET.get("service")
        if selected_service:
            form.fields["service"].initial = selected_service

    return render(request, "bookings/booking_form.html", {"form": form})


def booking_success(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    return render(request, "bookings/booking_success.html", {"booking": booking})
