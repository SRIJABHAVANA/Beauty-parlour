from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("book/", views.create_booking, name="create_booking"),
    path("booking-success/<int:booking_id>/", views.booking_success, name="booking_success"),
]
