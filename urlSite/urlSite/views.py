from django.http import HttpResponse
from django.shortcuts import render

MENU = {"Главная": "/", "Работы": "/works_page", "о сайте": "/about"}
IMAGES = [
        'images/work1.jpg',
        'images/work2.jpg',
        'images/work3.jpg',
        'images/work4.jpg',
        'images/work5.jpg'
    ]

def mainPage(request):
    title = "Главная страница"
    data = {"menu": MENU, "title": title}
    return render(request, "index.html",context=data)

def works_page(request):
    title = "Работы"
    data = {"menu": MENU, "title": title, "images": IMAGES}
    return render(request, "works.html",context=data)

def about_page(request):
    title = "Зачем этот сайт"
    data = {"menu": MENU, "title": title}
    return render(request, "about.html",context=data)