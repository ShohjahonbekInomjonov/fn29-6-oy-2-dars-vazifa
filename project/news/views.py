from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

# Create your views here.

def index(request: HttpRequest):
    return HttpResponse('<h1 align="center">Hello World!</h1>')

def about(request: HttpRequest):
    return HttpResponse('<h1 align="center">Bu about sahifasi</h1>')

def hayr(request: HttpRequest):
    return HttpResponse('<h1 align="center">Hayr bolalar</h1>')