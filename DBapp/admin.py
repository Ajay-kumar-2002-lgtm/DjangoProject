from django.contrib import admin
from .models import department, employee, student
# Register your models here.

admin.site.register(department)
admin.site.register(employee)       
admin.site.register(student)