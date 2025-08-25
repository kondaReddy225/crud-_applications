from django.shortcuts import render
from django.views import View

# Create your views here.
class jkr(View):
    def get(self,req):
        return render(req,'second_html/insert1.html')
class jkr(View):
    def post(self,req):
     deptno=int(req.POST['no'])
     deptname=req.POST(['name'])  
     location=req.POST(['landmark'])
     deptid=int(req.POST['idcard'])
     obj=rebder(deptno='no',deptname='name')


