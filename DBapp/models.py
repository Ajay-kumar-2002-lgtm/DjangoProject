from django.db import models

# Create your models here.

class department(models.Model):
    deptid=models.IntegerField(primary_key=True)
    deptname=models.CharField(max_length=100)
    deptlocation=models.CharField(max_length=100)
    
    def __str__(self):
        return self.deptname

class employee(models.Model):
    empid=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=100)
    empemail=models.CharField(max_length=100)
    dept_id=models.ForeignKey(department,on_delete=models.SET_NULL,null=True)
    profilepic=models.ImageField(upload_to='profilepics/',null=True)
    profilevideo=models.FileField(upload_to='profilevideos/',null=True)
    def __str__(self):
        return self.empname
    
class student(models.Model):
    sid=models.IntegerField()
    sname=models.CharField(max_length=100)
    semail=models.CharField(max_length=100)
    
    def __str__(self):
        return self.sname
    


















    