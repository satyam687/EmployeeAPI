from django.db import models
from django.urls import reverse
# Create your models here.
class Employee(models.Model):
 eno=models.IntegerField()
 ename=models.CharField(max_length=34)
 emobile=models.CharField(max_length=12)
 eaddress=models.CharField(max_length=35)
 esalary=models.FloatField()
 def get_absolute_url(self):
   return reverse('detail',kwargs={'pk':self.pk})
 
