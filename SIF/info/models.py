from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    roll_no=models.IntegerField()
    enroll=models.IntegerField()
    dob=models.DateField()
    title=models.CharField(max_length=100)
    def __str__(self):
        return self.name