from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, "fruits/index.html")

def about(request):
    return render(request, 'fruits/about.html')

def fruit(request):
    return render(request, 'fruits/fruit.html')