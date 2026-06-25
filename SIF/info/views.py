from django.shortcuts import render,redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from .models import Student

# Create your views here.
def home(request):
    data=Student.objects.all()
    return render(request,"home.html",{"data":data})

def user_login(request):
    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect("home")
    else:
        form=AuthenticationForm()

    return render(request,"login.html",{"form":form})

def user_logout(request):
    logout(request)
    return redirect("login")

def add_details(request):
    if request.method=="POST":
        name=request.POST.get("name")
        roll_no=request.POST.get("roll_no")
        enroll=request.POST.get("enroll")
        dob=request.POST.get("dob")
        title=request.POST.get("title")
        Student.objects.create(name=name, roll_no=roll_no, enroll=enroll, dob=dob, title=title)
        return redirect("home")
    
    return render(request,"form.html")

def edit_details(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST.get("name")
        student.roll_no = request.POST.get("roll_no")
        student.enroll = request.POST.get("enroll")
        student.dob = request.POST.get("dob")
        student.title = request.POST.get("title")
        student.save()
        return redirect("home")
    
    return render(request, "form.html", {"data": student})

def delete_details(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect("home")