from django.db import models


class Booking(models.Model):
    SERVICE_CHOICES = [
        ("Facial", "Facial"),
        ("Hair Styling", "Hair Styling"),
        ("Bridal Makeup", "Bridal Makeup"),
        ("Manicure", "Manicure"),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    service = models.CharField(max_length=100, choices=SERVICE_CHOICES)
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service}"
