from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import usersdatas
from .serializer import userSerializer


@api_view(['POST'])
def create_user(request):
    phone=request.data.get('phone')
    emai=request.data.get('email')
    con=request.data.get('confirm')
    password=request.data.get('password')
    s=userSerializer(data=request.data)
    if len(phone)!=10:
        return Response({'error':'phonenum must be greater than 10'},status=status.HTTP_400_BAD_REQUEST)
    if usersdatas.objects.filter(email=emai).exists():
        return Response({'error':'email already registered'},status=status.HTTP_400_BAD_REQUEST)
    if password!=con:
        return Response({'error':'password doesnt match'},status=status.HTTP_400_BAD_REQUEST)
    if s.is_valid():
        s.save()
        return Response({"message":"Data Created","Data":s.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":"invalid data","errors":s.errors},status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['POST'])
def login_user(request):
    emai=request.data.get('email')
    password=request.data.get('password')
    if usersdatas.objects.filter(email=emai).exists():
        a=usersdatas.objects.get(email=emai)
        if a.password==password:
            return Response({'message':'login successfull'},status=status.HTTP_200_OK)
        else:
            return Response({"error":'password invalid'},status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({'error':'email not registered'},status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_users(request):
    g=usersdatas.objects.all()
    s=userSerializer(g,many=True)
    return Response (s.data,status=status.HTTP_200_OK)

@api_view(['PUT'])
def updata_user(request,pk):
    a=usersdatas.objects.get(pk=pk)
    s=userSerializer(a,data=request.data)
    if s.is_valid():
        s.save()
        return Response({"message":"Data updated","data":s.data})
    else:
        return Response({"message":"invalid username or password","errors":s.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(["Delete"])
def delete_user(request,pk):
    d=usersdatas.objects.get(pk=pk)
    d.delete()
    return Response({"message":"Data deleted"},status=status.HTTP_200_OK)

@api_view(['GET'])
def single_user(request,pk):
    b=usersdatas.objects.get(pk=pk)
    s=userSerializer(b)
    return Response(s.data,status=status.HTTP_200_OK)    