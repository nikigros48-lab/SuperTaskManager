from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

def home_page(request: HttpRequest) -> HttpResponse:
    context = {"title": "Домашняя страница", "description": "Описание домашней страницы", "user": request.user}
    return render(request, "info/home.html", context)


def about_page(request: HttpRequest) -> HttpResponse:
    return render(request, "info/about.html", {"user": request.user})