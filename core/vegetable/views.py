from django.shortcuts import render , redirect
from vegetable.models import  *

# authetication code
# from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib.auth import get_user_model
# Create your views here.

User = get_user_model()

@login_required(login_url="/login/")
def receipes(req):

    if req.method == "POST":
        data = req.POST
        rname = data.get('rname')
        rdescription = data.get('rdescription')
        rimage = req.FILES['rimage']
        print(f"name :{rname} == description : {rdescription}")
        print(f"image : {rimage}")

        Receipe.objects.create(receipeName = rname,receipeDescription=rdescription,receipeImage=rimage)

        return redirect('/receipes/')

    queryset = Receipe.objects.all()
    search_item = req.GET.get('rname')
    if search_item:
        queryset = queryset.filter(receipeName__icontains = search_item)

    return render(req,'receipes.html',context={'receipes':queryset})

@login_required(login_url="/login/")
def deletereceipe(req,id):
    queryset = Receipe.objects.get(id=id)
    # print(queryset.receipeName)
    # print(queryset.receipeDescription)
    queryset.delete()
    return redirect('/receipes/')

@login_required(login_url="/login/")
def updatereceipe(req,id):

    queryset = Receipe.objects.get(id=id)

    if req.method == "POST":
        data = req.POST
        rname = data.get('rname')
        rdescription = data.get('rdescription')
        rimage = req.FILES.get('rimage')

        queryset.receipeName = rname
        queryset.receipeDescription = rdescription
        
        if rimage:
            queryset.receipeImage = rimage

        queryset.save()
        return redirect('/receipes/')
    
    return render(req,'update.html',context={'receipe':queryset})


# authication project

# registering user

def register_page(req):
    if req.method == "POST":
        first_name = req.POST.get("first_name")
        last_name = req.POST.get("last_name")
        username = first_name + last_name  # username is mandatory as it is
        password = req.POST.get("password")

        user = User.objects.filter(username=username)

        if user.exists():
            messages.info(req,'user already exist')
            return redirect("/register/")

        user = User.objects.create(first_name = first_name,last_name = last_name,username=username)

        user.set_password(password) # encrypted password
        
        user.save()

        messages.info(req,'account created successfully!')
        return redirect('/register/')

    return render(req,'register.html')

def login_page(req):
    if req.method == "POST":
        
        username = req.POST.get('username')
        password = req.POST.get("password")

        if not User.objects.filter(username=username).exists():
            messages.info(req,'invalid user name')
            return redirect('/login/')

        user = authenticate(username=username,password=password)

        if user is None:
            messages.info(req,'invalid credential')
            return redirect('/login/')
        else:
            # start session
            login(req,user)
            return redirect('/students/')



    return render(req,'login.html')

def logout_page(req):
    logout(req)
    return redirect('/login/')


# student card
from django.db.models import Q

@login_required(login_url='/login/')
def get_Student(request):
    queryset = student.objects.all()

    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(
            Q(student_name__icontains=search) |
            Q(department__department__icontains = search)|
            Q(student_id__Student_id__icontains=search)     
        )

    paginator = Paginator(queryset, 10)  # Show 25 contacts per page.
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request,'students.html',context={'queryset':page_obj})

from django.db.models import Sum
from vegetable.seed import Marks, generate
def see_marks(request,student_id):
    generate()
    queryset = SubjectMarks.objects.filter(Student__student_id__Student_id=student_id)

    total_marks = queryset.aggregate(total_marks=Sum('marks'))

    return render(request, "seemarks.html",context={'queryset':queryset,'total_marks':total_marks})
   


    

   
    

