from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import empdata
from .serializer import empSerializer
import random


@api_view(['POST'])
def create_emp(request):
    phone=request.data.get("phone")
    emai=request.data.get("email")
    con=request.data.get('confirm')
    password=request.data.get('password')
    s=empSerializer(data=request.data)
    if len(phone)!=10:
        return Response({'error':'phonenum must be greater than 10'},status=status.HTTP_400_BAD_REQUEST)
    if empdata.objects.filter(email=emai).exists():
        return Response({'error':'email already registered'},status=status.HTTP_400_BAD_REQUEST)
    if password!=con:
        return Response({'error':'password doesnt match'},status=status.HTTP_400_BAD_REQUEST)
    a=random.randint(0000,9999)
    c=f'EMP {a}'
    if s.is_valid():
        s.save(empid=c)
        return Response({"message":"Data Created","Data":s.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":"invalid data","errors":s.errors},status=status.HTTP_400_BAD_REQUEST)
    
    
@api_view(['POST'])
def login_user(request):
    emai=request.data.get('email')
    password=request.data.get('password')
    if empdata.objects.filter(email=emai).exists():
        a=empdata.objects.get(email=emai)
        if a.password==password:
            return Response({'message':'login successfull'},status=status.HTTP_200_OK)
        else:
            return Response({"error":'password invalid'},status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({'error':'email not registered'},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_employee(request):
    a=request.query_params.get('empid')
    n=request.query_params.get("empname")
    b=empdata.objects.all()
    
    if n:
        b=b.filter(empname__exact=n)
    if a:
        b=b.filter(empid__exact=a)
    s=empSerializer(b,many=True)
    return Response(s.data,status=status.HTTP_200_OK)