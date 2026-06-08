from django.shortcuts import redirect,  render

from Myapp.models import user_table

# Create your views here.
def user_details(request):
    return render(request,"user_details.html")

def user_details_POST(request):
    Name=request.POST['user_name']
    State=request.POST['State']
    Email=request.POST['Email']
    Place=request.POST['Place']
    Phone=request.POST['Phone']
    Gender=request.POST['Gender']

    ob=user_table()
    ob.Name=Name
    ob.State=State
    ob.Email=Email
    ob.Phone=Phone
    ob.Place=Place
    ob.Gender=Gender
    ob.save()
    return redirect ('/Myapp/user_details')

def viewuser(request):
    ob=user_table.objects.all()
    return render(request,'table.html',{'data':ob})

def deleteuserdetails(request,id):
    ob=user_table.objects.get(id=id)
    ob.delete()
    return redirect('/Myapp/viewuser')

def edituser(request,id):
    request.session['uid']=id
    ob=user_table.objects.get(id=id)
    return render(request,"edit.html",{"val":ob})

def edituser_post(request):
    Name=request.POST['user_name']
    State=request.POST['State']
    Email=request.POST['Email']
    Place=request.POST['Place']
    Phone=request.POST['Phone']
    Gender=request.POST['Gender']
    ob=user_table.objects.get(id=request.session['uid'])
    ob.Name=Name
    ob.Place=Place
    ob.Email=Email
    ob.Phone=Phone
    ob.State=State
    ob.Gender=Gender
    ob.save()
    return redirect('/Myapp/viewuser')
