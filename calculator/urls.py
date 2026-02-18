from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.calculator),
    path('strrev', views.strrev),
    path('username_validator', views.username_validator),
    path('email_validator', views.email_validator)
]