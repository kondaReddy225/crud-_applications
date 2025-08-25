from django.db import models

# Create your models here.
class BOOKLIB(models.Model):
    Bookname=models.CharField(max_length=20)
    Authorname=models.CharField(max_length=20)
    Publicationyear=models.IntegerField()
    Salary=models.IntegerField(null=True)