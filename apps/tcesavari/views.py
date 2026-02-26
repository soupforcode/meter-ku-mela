from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import RideForm
from .models import Ride


def ride_list(request):
    rides = Ride.objects.filter(
        departure_time__gte=timezone.now(),
    ).select_related("host").order_by("departure_time")
    return render(request, "tcesavari/ride_list.html", {"rides": rides})


@login_required
def ride_create(request):
    if request.method == "POST":
        form = RideForm(request.POST)
        if form.is_valid():
            ride = form.save(commit=False)
            ride.host = request.user
            ride.save()
            messages.success(request, "Ride posted.")
            return redirect("tcesavari:ride_list")
    else:
        form = RideForm()
    return render(request, "tcesavari/ride_form.html", {"form": form})


@login_required
def my_rides(request):
    rides = Ride.objects.filter(host=request.user).order_by("-departure_time")
    return render(request, "tcesavari/my_rides.html", {"rides": rides})


@login_required
def ride_delete(request, pk):
    ride = get_object_or_404(Ride, pk=pk, host=request.user)
    if request.method == "POST":
        ride.delete()
        messages.success(request, "Ride removed.")
    return redirect("tcesavari:my_rides")
