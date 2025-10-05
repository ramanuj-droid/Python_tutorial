from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render
from .models import TeamMember

"""def About(request):
    return HttpResponse("Welcome to the about page")"""

def home(request):
    return render(request, 'myapp/home.html')

def about(request):
    team = TeamMember.objects.all()
    return render(request, 'myapp/about.html', {'team': team})


