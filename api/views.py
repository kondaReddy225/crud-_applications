from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.response import Response
from BOOKS.models import BOOKLIB
from .serializer import BookSerializer
from rest_framework .decorators import api_view
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED,HTTP_400_BAD_REQUEST
import json

# Create your views here.
@api_view(['GET','POST'])
def getemployee(req):
    if req.method == 'GET':
        book=BOOKLIB.objects.all()
        #book_data=[{'Bookname':i.Bookname,'Authorname':i.Authorname,'Publicationyear':i.Publicationyear}for i in book]
        #json_data=json.dumps(book_data)
        serial_data=BookSerializer(book,many=True)
        return Response(serial_data.data)
    if req.method == 'POST':
        bookserializer=BookSerializer(data=req.data)
        if bookserializer.is_valid()==True:
            #print(bookserializer.validated_data)
            bookserializer.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(bookserializer.erros,status=HTTP_400_BAD_REQUEST)
        

@api_view(['PUT','DELETE','GET'])        
def Modifybooklib(req,pk): 
    def get_inner(pk):
        try:
            emp=BOOKLIB.objects.get(id=pk)
            return emp
        except BOOKLIB.DoesNotExist:
            return Response(status=HTTP_400_BAD_REQUEST)
    if req.method == 'GET':
        emp=get_inner(pk)
        empserializer_obj=BookSerializer(emp)
        return Response(empserializer_obj.data,status=HTTP_200_OK)
    if req.method == 'DELETE':
        obj=get_inner(pk)
        obj.delete()
        return Response(HTTP_200_OK)
    if req.method == 'PUT':
        emp=get_inner(pk)
        bookserializer_obj=BookSerializer(emp,data=req.data)
        if  bookserializer_obj.is_valid()== True:
            bookserializer_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(bookserializer_obj.erros,status=HTTP_400_BAD_REQUEST)     
