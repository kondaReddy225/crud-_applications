from django.shortcuts import render
from BOOKS.models import BOOKLIB
from django.http import JsonResponse
import json
from rest_framework.decorators import api_view
from .serializer import BookSerializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED,HTTP_400_BAD_REQUEST
# Create your views here.
@api_view(['GET','POST'])
def GetBook(req):
    if req.method == 'GET':
        get_all=BOOKLIB.objects.all()
        #data=[{'bookno':rec.id,'bookname':rec.Bookname,'authorname':rec.Authorname,'year':rec.Publicationyear}for rec in get_all]
        #json_data=json.dumps(data)
        json_data=BookSerializer(get_all,many=True)
        return Response(json_data.data)
    if req.method == 'POST':
        post_serializer=BookSerializer(data=req.data)
        if post_serializer.is_valid() == True:
            print(post_serializer.validated_data)
            post_serializer.save()
            return Response(status=HTTP_200_OK )
        else:
            return Response(post_serializer.errors,status=HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def updateBook(req,pk):
    def inner(pk):
         one_get=BOOKLIB.objects.get(id=pk)
         return one_get
    if req.method == 'GET':
        get_two=inner(pk)
        data_get=BookSerializer(get_two)
        return Response(data_get.data,status=HTTP_200_OK)
    if req.method == 'PUT':
        put_data=inner(pk)
        all_data=BookSerializer(put_data,data=req.data)
        if all_data.is_valid() == True:      
            all_data.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(all_data.errors,status=HTTP_400_BAD_REQUEST)