from django.urls import path
from .views import create_emp,login_user,get_employee

urlpatterns=[path('create/',create_emp),
            path('login/',login_user),
            path('filterdata',get_employee)
]