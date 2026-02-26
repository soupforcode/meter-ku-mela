import datetime

from django import forms
from django.utils import timezone

from .models import Ride


def _default_departure():
    today = timezone.localdate()
    return timezone.make_aware(datetime.datetime.combine(today, datetime.time(17, 0)))


class RideForm(forms.ModelForm):
    class Meta:
        model = Ride
        fields = ["destination", "departure_time", "seats_available", "contact_info"]
        widgets = {
            "destination": forms.TextInput(attrs={
                "placeholder": "e.g. Mattuthavani Bus Stand",
            }),
            "departure_time": forms.DateTimeInput(attrs={
                "type": "datetime-local",
            }),
            "seats_available": forms.NumberInput(attrs={
                "min": 1,
                "max": 6,
            }),
            "contact_info": forms.TextInput(attrs={
                "placeholder": "Phone or Instagram handle",
            }),
        }
        labels = {
            "destination": "Destination",
            "departure_time": "Departure time",
            "seats_available": "Seats available",
            "contact_info": "Contact info",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.initial.get("departure_time") and not self.data:
            self.initial["departure_time"] = _default_departure().strftime("%Y-%m-%dT%H:%M")

    def clean_departure_time(self):
        dt = self.cleaned_data["departure_time"]
        if dt <= timezone.now():
            raise forms.ValidationError("Departure time must be in the future.")
        return dt
