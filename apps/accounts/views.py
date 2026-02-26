from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import SignupForm


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("tcesavari:ride_list")

    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("tcesavari:ride_list")
    else:
        form = SignupForm()

    return render(request, "accounts/signup.html", {"form": form})
