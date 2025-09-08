from django.shortcuts import render

# Create your views here.

def cart(request):
    return render(request, 'cart.html')

def contact(request):
    return render(request, 'contact.html')

def login(request):
    return render(request, 'login.html')

def register(request):
    return render(request, 'register.html')

def wishlist(request):
    return render(request, 'wishlist.html')





