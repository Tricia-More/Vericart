from django.urls import path 
from . import views

urlpatterns = [
    path('display', views.display_payment, name='display'),
    path('success', views.success, name='success'),
]
