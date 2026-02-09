from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Student(models.Model):
    registerationnumber=models.CharField(max_length=100)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    photo=models.CharField(max_length=500)
    phnum=models.CharField(max_length=100)
    Dob=models.CharField(max_length=100)
    course=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    USER=models.OneToOneField(User,on_delete=models.CASCADE)



class Uploads(models.Model):
    File=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)


class Doubts(models.Model):
    doubts=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    UPLOADS=models.ForeignKey(Uploads,on_delete=models.CASCADE)