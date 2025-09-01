from django.shortcuts import render , redirect
from django.contrib.auth.models import User
from django.contrib import messages
# Create your views here.
def home_page(request):
    return render(request,'home.html')

def register(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']


        if User.objects.filter(username=username).exists():
            messages.info(request,'user name already taken')
            return render(request,'register.html')
            messages.info(request,'user name already taken')

        User.objects.create_user(username=username,password=password)
    
        return redirect('/')
    return render(request,'register.html')

from django.http import HttpResponse
def login(request):
    return HttpResponse("Login Page")