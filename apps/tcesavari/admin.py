from django.contrib import admin

from .models import Ride


@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ["destination", "host", "departure_time", "seats_available"]
    list_filter = ["departure_time"]
    search_fields = ["destination", "host__username"]
