from django.urls import path
from .views import index, about, hayr

urlpatterns = [
    path('', index, name="index"),
    path('about/', about, name="about"),
    path('hayr/', hayr, name="hayr"),
]