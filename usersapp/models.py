from django.db import models

# Create your models here.
class usersdatas(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=10)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
def __str__ (self):
    return self.username