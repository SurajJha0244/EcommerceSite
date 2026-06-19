from django.urls import path
from . import  views



urlpatterns = [
    path("musicapp/", views.say_hello),
    path("",views.index),
]