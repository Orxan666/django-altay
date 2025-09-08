from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("index", views.index),
    path("", views.detail, name="detail"),
    path("", views.shop, name="detail"),    
]