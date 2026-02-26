from django.conf import settings
from django.db import models


class Ride(models.Model):
    host = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rides",
    )
    destination = models.CharField(max_length=100)
    departure_time = models.DateTimeField()
    seats_available = models.IntegerField(default=2)
    contact_info = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["departure_time"]

    def __str__(self):
        return f"{self.destination} — {self.departure_time:%b %d, %I:%M %p}"
