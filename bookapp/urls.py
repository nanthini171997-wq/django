from django.urls import path
from .views import create_Book,get_book,update_Book,delete_book,single_book

urlpatterns =[path("create/",create_Book),
              path('get',get_book),
              path('update/<int:pk>',update_Book),
              path('delete/<int:pk>',delete_book),
              path('single/<int:pk>',single_book)]