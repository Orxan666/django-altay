from django.urls import path
from . import views

urlpatterns = [
    path("blogs", views.cart, name="cart"),
    path("blogs", views.contact, name="contact"),
    path("blogs", views.login, name="login"),
    path("blogs", views.register, name="register"),
    path("blogs", views.wishlist, name="wishlist"),
]