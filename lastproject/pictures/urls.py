from django.urls import path
from .views import index, about, fruit

urlpatterns = [
    path('', index, name="index"),
    path('about/', about, name="about"),
    path('fruit/', fruit, name="fruit"),
    
]