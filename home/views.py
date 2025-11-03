from django.shortcuts import render,redirect
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.models import User, auth
from .models import Profile, Admins


def signup(request):
    if request.method == 'POST':
        username = request.POST['username'] #gets the value of the data using th ename pf the input
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password == password2:
            if User.objects.filter(email=email).exists():
                messages.info(request, 'Email Taken')
                return redirect('signup')
            elif User.objects.filter(username=username).exists():
                messages.info(request, 'Username Taken')
                return redirect ('signup')
            else:
                user = User.objects.create_user(username=username, email=email, password=password)
                user.save()

                #log user in and direct to settings page

                #create a profile oject for the new user 
                user_model = User.objects.get(username=username)
                new_profile = Profile.objects.create(user=user_model, id_user=user_model.id)
                new_profile.save()
                if '@admin' in username:
                     adm = Admins.objects.create(name=username, password=password)
                     adm.save()

                return redirect('signin')
        else:
            messages.info(request, 'Passwords do not match')
            return redirect('signup')

    else:
        return render(request, 'signup.html')
    
def signin(request):
        
        if request.method == 'POST':
            username = request.POST['username']
            password = request.POST['password']

            user = auth.authenticate(username=username, password=password)

            if user is not None:#if the user is in our db
                if '@admin' in username:
                    return redirect ('/products/catalog')
                else:
                    auth.login(request, user)
                    return redirect('/products/land')

            
            else:
                messages.info(request, 'INVALID CREDENTIALS')
                return redirect('signin')
        else:
            return render(request, 'signin.html')




# Create your views here.
