from django.shortcuts import render
from .models import Jewellery

# Create your views here.

def login_page(request):
    return render(request, 'shop/login.html')

def signup_page(request):
    return render(request, 'shop/signup.html')

def index(request):
    items = Jewellery.objects.all()
    return render(request, 'shop/index.html', {'items': items})