from django.shortcuts import render
from .models import Product, ProductComment

MENU = {"Главная": "/", "Работы": "/works_page", "о сайте": "/about"}
IMAGES = [
        'images/work1.jpg',
        'images/work2.jpg',
        'images/work3.jpg',
        'images/work4.jpg',
        'images/work5.jpg'
    ]

def works_page(request):
    products = Product.objects.all()
    title = "Работы"
    data = {"menu": MENU, "title": title, "images": IMAGES, "products": products}
    return render(request, "works.html",context=data)

def add_comment_page(request):
    products = Product.objects.values("id", "name")
    title = "Добавить комментарий"
    data = {"menu": MENU, "title": title, "images": IMAGES, "products": products}
    return render(request, "./add_comment.html",context=data)

def thanks_page(request):
    user_name = request.POST["user_name"]
    comment = request.POST["comment"]
    product = Product.objects.get(pk=request.POST["products"])
    ProductComment.objects.create(user_name=user_name, comment=comment, product=product)
    title = "Спасибо за коммент"
    data = {"menu": MENU, "title": title, "user_name":user_name}
    return render(request, "./thanks.html",context=data)