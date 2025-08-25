from django.shortcuts import render,redirect
from django. http import HttpResponse
from .models import BOOKLIB

# Create your views here.
def books(req):
   return HttpResponse('KING ')
def booksinsert(req):
   if req.method=='GET':
      return render(req,'insert.html')
   if req.method=='POST':
      booktitle=req.POST['bookno']
      author=req.POST['autname']
      year=req.POST['year']
      obj=BOOKLIB.objects.create(Bookname=booktitle,Authorname=author,Publicationyear=year)
      return redirect('selecturl')
   
def select(req):
      if req.method =='GET':
         res=BOOKLIB.objects.all()
         return render(req, 'select.html',{'result':res})
def updatebook(req,pk):
   if req.method == 'GET':
       upobj=BOOKLIB.objects.get(id=pk)
      # print(upobj)
       return render(req,'update.html',{'update':upobj})
   if req.method == 'POST':
       idno=int(req.POST['idno'])
       bookno=req.POST['bookno']
       aut=req.POST['aut']
       pub=int(req.POST['pub'])
       obj=BOOKLIB(id=idno,Bookname=bookno,Authorname=aut,Publicationyear=pub)
       obj.save()
       return redirect('selecturl')
def deletebook(req,pk):
    if req.method =='GET':
        dobj=BOOKLIB.objects.get(id=pk)  
        return render(req,'delete.html',{'delete':dobj})
    if req.method == 'POST':
          BOOKLIB.objects.get(id=pk).delete()
          return redirect('selecturl')