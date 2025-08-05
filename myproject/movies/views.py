from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

# Create your views here.

def index(request: HttpRequest):
    return HttpResponse("<h1>Bu movies sahifasi bu sahifada siz o'zizga yoqqan kinoki topib bepul ko'rishingiz mumkin</h1>")

def about(request: HttpRequest):
    return HttpResponse("<h1>Salom bu sahifa kinolar haqida ma'lumot beradi. O'zingiz xohlagan kino haqida xohlagancha ma'lumot olishingiz mumkin</h1>")

def hayr(request: HttpRequest):
    return HttpResponse("<h1>Bu sahifa bizning keyingi versiyani ishlab chiqishimiz uchun yaratildi siz bundan keyingi projectda bizning html faylimizni ko'rishingiz mumkin</h1>")