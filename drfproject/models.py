from django.db import models

# Create your models here.

class Student(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    description = models.TextField()
    enrollment_date = models.DateField(auto_now=True)
    
    def __str__(self): 
        return self.name

    