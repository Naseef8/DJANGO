from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login

# Create your views here.

def login_get(request):
    return render(request,"login.html")

def login_post(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(request,username=username,password=password)
        if user is not None:
            if user.groups.filter (name="admin").exists():
                login(request,user)
                return redirect('/Myapp/admin_home/')
            elif user.groups.filter(name="User").exists():
                login(request,user)
                return redirect('/Myapp/User_home/')
        else:
            return redirect('/Myapp/login_get/')
        return render(request,'login.html')


def admin_home(request):
    return render(request,'admin/home.html')

def addcategory(request):
    return render(request,'admin/addcategory.html')

def addproduct(request):
    return render(request,'admin/addproduct.html')

def sendreplay(request):
    return render(request,'admin/sendreplay.html')

def viewcategory(request):
    return render(request,'admin/viewcategory.html')

def viewcomplaint(request):
    return render(request,'admin/viewcomplaint.html')

def viewproduct(request):
    return render(request,'admin/viewproduct.html')

def userviewcategory(request):
    return render(request,'user/viewcategory.html')

def userviewcomplaint(request):
    return render(request,'user/viewcomplaint.html')

def viewproduct(request):
    return render(request,'admin/viewproduct.html')

def register(request):
    return render(request,'register.html')







                
                






    