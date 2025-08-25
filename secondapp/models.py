from django.db import models

# Create your models here.
class department(models.Model):
    deptno=models.IntegerField(primary_key=True)
    deptname=models.CharField(max_length=40)
    deptid=models.IntegerField()
    location=models.CharField(max_length=40)

