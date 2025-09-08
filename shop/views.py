from django.shortcuts import render

# Create your views here.

def detail(request):
    return render(request, 'cdetail.html')

def index(request):
    return render(request, 'index.html')

def shop(request):
    return render(request, 'shop.html')

