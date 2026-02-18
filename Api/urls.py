from django.urls import path
from . import views 


urlpatterns=[
    path('employees/',views.EmployeeList.as_view(),name='employee-list'),
    path('modifyemployees/<int:pk>/',views.EmployeeList.as_view(),name='employee-detail')
]