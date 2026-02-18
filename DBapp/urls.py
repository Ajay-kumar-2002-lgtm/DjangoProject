from django.urls import path, include
from . import views   

urlpatterns = [
    path('insert/',views.insertemployee,name='insertemployee'),
    path('select/',views.selectemployee,name='selectemployee'),
    path('update/<int:empid>/',views.updateemployee,name='updateemployee'),
]
