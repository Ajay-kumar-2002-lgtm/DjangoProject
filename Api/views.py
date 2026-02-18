from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView
from django.views import View
from DBapp.models import employee
import json 
from .serializers import EmployeeSerializer
from rest_framework.response import Response
# Create your views here.

class EmployeeList(APIView):
    def get(self, request):
        employees = employee.objects.all()
        s_obj= EmployeeSerializer(employees, many=True)
        return Response(s_obj.data)
    def post(self, request):
        s_obj= EmployeeSerializer(data=request.data)
        if s_obj.is_valid():
            s_obj.save()
            return Response(s_obj.data, status=201)
        return Response(s_obj.errors, status=400)
    def delete(self,request):
        employee_id=request.data.get('id')
        try:
            employee_obj= employee.objects.get(id=employee_id)
        except employee.DoesNotExist:
            return Response(status=404)
        employee_obj.delete()
        return Response(status=204)  
