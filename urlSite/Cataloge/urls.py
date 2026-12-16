from django.urls import path
from .views import *

urlpatterns = [
    path('', works_page),
    path('add_comment/', add_comment_page),
    path('thanks/', thanks_page, name = "thanks_page"),
]