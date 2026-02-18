from django.urls import path
from . import views 

urlpatterns = [
    path('', views.show),
    path('contacts', views.display),
    path('about', views.about),
    
]