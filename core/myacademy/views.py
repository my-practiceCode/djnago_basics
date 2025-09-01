from django.shortcuts import render , redirect
from django.http import HttpResponse
from myacademy.models import *
import random
# Create your views here.
def home(request):

    Car.objects.create(carname=f"Nexon-{random.randint(0,100)}")
    
    students = [
        {'name':'anees','age':24,'grade':'A'},
        {'name':'umer','age':13,'grade':'B'},
        {'name':'ikram','age':27,'grade':'C'},
        {'name':'anees','age':24,'grade':'D'}
    ]

    text = """
    this is my first django project where am learning template engine basics.
    in template engine there are many tags are available that can use in html
    page to render backend data from server.
    """

    fruits = ['banana','orange','mango']

    return render(request,'index.html',context={
        'students':students,
        'text':text,
        'fruits':fruits,
        'page':'django 2025',
        }
    )

def contact(request):
    return render(request,'contact.html',context={
        'page':'contact',
    })


def about(request):
    return render(request,'about.html',context={'page':'about'})

from myacademy.utils import *
from django.conf import settings


def send_email(request):
    # send_email_to_client()
    subject = "attachment mail from django"
    message = "open this js file to run the code!!"
    receipent_list = ['hafizrehmananees786@gmail.com']
    file_path =f"{settings.BASE_DIR}/main.cpp"
    send_email_with_attachment(subject,message,receipent_list,file_path)
    return redirect('/')