from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('wordCat.urls')),
    path('', lambda request: redirect("wordCat:home"))
]
