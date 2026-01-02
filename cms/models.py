from django.db import models

# Create your models here.

class Student(models.Model):
    rollnumber=models.IntegerField(primary_key=True)
    studentname = models.CharField(max_length=25,default='')
    tamil=models.IntegerField()
    english=models.IntegerField()
    maths=models.IntegerField()
    science=models.IntegerField()
    social=models.IntegerField()
    

    
    