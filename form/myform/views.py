from django.shortcuts import render

# Create your views here.

def f(request):
    return render(request,'form.html')

def fd(request):
    n=request.GET.get("name")
    e=request.GET.get("email")
    a=request.GET.get("age")

    data={"name":n,"email":e,"age":a}
    return render(request,'formDetails.html',data)
