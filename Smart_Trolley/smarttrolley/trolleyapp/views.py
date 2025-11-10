from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

def login_page(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        user = authenticate(username=phone, password=password)

        if user is not None:
            login(request, user)
            return redirect('guile_choice')
        else:
            return render(request, 'login.html', {'error': 'Invalid phone or password'})
    
    return render(request, 'login.html')


def register_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confpassword = request.POST.get('confpassword')
        terms = request.POST.get('terms')

        # Check password match
        if password != confpassword:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        # Check Terms & Conditions
        if terms != "on":
            return render(request, 'register.html', {'error': 'Please agree to Terms & Conditions'})

        # Create user
        user = User.objects.create_user(username=phone, email=email, password=password, first_name=name)
        user.save()
        return redirect('login')

    return render(request, 'register.html')



def home_page(request):
    return render(request, 'home.html')


def guide_choice(request):
    return render(request, 'guide_choice.html')

def guide_steps(request):
    return render(request, 'guide_steps.html')  # We'll design this next
