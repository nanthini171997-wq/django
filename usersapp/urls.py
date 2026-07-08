from django.urls import path
from .views import create_user,get_users,updata_user,delete_user,single_user,login_user

urlpatterns=[
    path("create/",create_user),
    path("get/",get_users),
    path("update/<int:pk>",updata_user),
    path("delete/<int:pk>",delete_user),
    path("single/<int:pk>",single_user),
    path('login/',login_user)

]