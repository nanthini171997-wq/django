from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from.serializer import BookSerializer

@api_view(['POST'])
def create_Book(request):
    s=BookSerializer(data=request.data)
    if s.is_valid():
        s.save()
        return Response({"message":"DATA CREATED SUCCESSFULLY",'data':s.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":"INVALID DATA","errors":s.errors},status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
def get_book(request):
    a=request.query_params.get('author')
    n=request.query_params.get("name")
    b=Book.objects.all()
    if n:
        b=b.filter(Bookname__exact=n)
    if a:
        b=b.filter(Authorname__exact=a)
    s=BookSerializer(b,many=True)
    return Response(s.data,status=status.HTTP_200_OK)

@api_view(['PUT'])
def update_Book(request,pk):
    b=Book.objects.get(pk=pk)
    s=BookSerializer(b,data=request.data)
    if s.is_valid():
        s.save()
        return Response({"message":"data updated","data":s.data},status=status.HTTP_201_CREATED)
    else:
        return Response (s.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_book(request,pk):
    b=Book.objects.get(pk=pk)
    b.delete()
    return Response({'message':'data deleted'},status=status.HTTP_200_OK)
    
@api_view(['GET'])
def single_book(request,pk):
    b=Book.objects.get(pk=pk)
    s=BookSerializer(b)
    return Response(s.data,status=status.HTTP_200_OK)    