from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse, JsonResponse 
from django.contrib.auth.models import User, auth
from products.models import Product
from .models import Payment



def display_payment (request):
    display = Payment.objects.all()
    #prod = get_object_or_404(Product)

    
    
    return render (request, 'display.html', {'display': display},) #{'prod': prod})

def success(request):
    return render (request, 'success.html')





    



