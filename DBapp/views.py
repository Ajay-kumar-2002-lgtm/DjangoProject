from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import employee, department, student
from django.contrib import messages

# Create your views here.

def insertemployee(request):
    if request.method == "GET":
        dlist = department.objects.all()
        return render(request, 'DBapp/insertemployee.html', {'departments': dlist})

    if request.method == "POST":
        eid = int(request.POST['empid'])
        ename = request.POST['empname']
        email = request.POST['empemail']
        dept_id = request.POST['dept_id']  # <-- needed
        dept_obj = department.objects.get(deptid=dept_id)
        profilepic = request.FILES.get('profilepic')
        profilevideo = request.FILES.get('profilevideo')
        eobj = employee.objects.create(
            empid=eid,
            empname=ename,
            empemail=email,
            dept_id=dept_obj,
            profilepic=request.FILES.get('profilepic'),
            profilevideo=request.FILES.get('profilevideo')
        )
        messages.success(request, "Employee inserted successfully")
        dlist = department.objects.all()
        return render(request,'DBapp/insertemployee.html',{ 'departments': dlist })

def selectemployee(request):
    elist=employee.objects.all()
    return render(request,'DBapp/selectemployee.html',{'employees':elist})

def updateemployee(request,empid):
    if request.method=="GET":
        eobj=employee.objects.get(empid=empid)
        return render(request,'DBapp/updateemployee.html',{'employee':eobj})
    if request.method=="POST":
        ename=request.POST.get('empname','')
        email=request.POST.get('empemail','')
        eobj=employee(empid=empid,empname=ename,empemail=email)
        eobj.save()
        messages.success(request, "Employee updated successfully")
        return redirect("selectemployee")
    
    