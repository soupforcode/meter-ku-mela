from django.urls import path

from . import views

app_name = "tcesavari"

urlpatterns = [
    path("", views.ride_list, name="ride_list"),
    path("offer/", views.ride_create, name="ride_create"),
    path("my-rides/", views.my_rides, name="my_rides"),
    path("my-rides/<int:pk>/delete/", views.ride_delete, name="ride_delete"),
]
