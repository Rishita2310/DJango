from django.shortcuts import render, redirect
from .models import Movie

def home(request):
    return render(request, 'home.html')


def add(request):

    if request.method == "POST":
        Movie.objects.create(
            name=request.POST.get('name'),
            director=request.POST.get('director'),
            rating=request.POST.get('rating'),
            date=request.POST.get('date')
        )

        return redirect('show')

    return render(request, 'add.html')


def show(request):

    search = request.GET.get('search')

    if search:
        d1 = Movie.objects.filter(name__icontains=search)
    else:
        d1 = Movie.objects.all()

    return render(request, 'show.html', {'d1': d1})