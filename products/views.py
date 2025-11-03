from django.shortcuts import render
from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.models import User, auth
from .models import Product
from pay.models import Payment



def add(request):
    if request.method =='POST':
        name = request.POST['name']
        description = request.POST['description']
        price = request.POST['price']
        quantity = request.POST['quantity']
        ide = request.POST['ide']
      
        

        prod = Product.objects.create(name=name, description=description, price=price, quantity=quantity, id=ide)
        prod.save()

        return redirect ('/products/catalog')
    
    else:
        return render (request, 'add.html')

def land(request):
    return render (request, 'land.html')
def catalog(request):
    products = Product.objects.all()
    
    return render (request, 'catalog.html', {'products': products})

def cart(request, product_id):
    prod = get_object_or_404(Product, id=product_id)
    return render (request, 'cart.html',{'prod': prod})
def edit(request, product_id):
    prod = get_object_or_404(Product, id=product_id) 
    prod.delete()
    return redirect ('/products/catalog')

def update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        product.name = request.POST.get("name", product.name)
        product.price = request.POST.get("price", product.price)
        product.description = request.POST.get("description", product.description)

        #if "image" in request.FILES:
            #product.image = request.FILES["image"]

        product.save()
        return redirect("catalog")  # Redirect to catalog after updating

    #return render(request, "update_product.html", {"product": product})
    return render(request, 'update.html', {'product':product})

def land(request):
    products = Product.objects.all()
    return render (request, 'land.html', {'products': products})


def pay(request):
    #prod = get_object_or_404(Product, id=product_id)
    #prod.save()

    if request.method == 'POST':
        card_number = request.POST['card_number']
        exp_date = request.POST['exp_date']
        cvv = request.POST['cvv']
        card_name = request.POST['card_name']
        price = request.POST['price']



        new = Payment.objects.create(card_number=card_number, exp_date=exp_date, cvv=cvv, card_name=card_name, price=price)
        new.save()
        
        return redirect ('/pay/success')
    return render (request, 'pay.html')
