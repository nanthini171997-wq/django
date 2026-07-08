from django.db import models

# Create your models here.
class empdata(models.Model):
    empname=models.CharField(max_length=100)
    empid=models.CharField(max_length=20,null=True,blank=True)
    email=models.EmailField()
    phone=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    def __str__(self):
        return self.empname
    
    
