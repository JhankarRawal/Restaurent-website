from django.shortcuts import render,redirect
from datetime import datetime
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

import re
# Create your views here.
@login_required(login_url='log_in')
def index(request):
    date=datetime.now()
    return render(request,'main/index.html',{'date':date})
def about(request):
    return render(request,'main/about.html')
def menu(request):
    return render(request,'main/menu.html')
def contact(request):
    return render(request,'main/contact.html')
def services(request):
    return render(request,'main/services.html')

'''
================================================
================================================
          Authentication part
================================================
===============================================

'''

def register(request):
    if request.method=='POST':
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        username=request.POST.get('username')
        email=request.POST.get("email")
        password=request.POST.get('password')
        password1=request.POST.get('password1')
        
        
        try:
            if username.lower() in password.lower():
                messages.error(request,"Your password is too similar to username")
                return redirect('register')
            if not re.search(r"[A-Z]",password):
                messages.error(request,'Your password should contain at least one Capital letter')
                return redirect('register') 
            if not re.search(r"\d",password):
                messages.error(request,'Your password should contain at least one digit Capital letter')
                return redirect('register') 
            
            
            validate_password(password)
            if password==password1:
                if User.objects.filter(username=username).exists():
                    messages.info(request,'username is already exists')
                    return redirect('register')
                elif User.objects.filter(email=email).exists():
                    messages.info(request,"email is already exists")
                    return redirect('register')
                
                else:
                    User.objects.create_user(first_name=first_name,last_name=last_name,username=username,email=email,password=password)
                    
                    return redirect('log_in')
                            
            else:
                messages.error(request,'Your password doesnot match!!!!')
                return redirect('register')
        except ValidationError as e:
            for error in e.messages:
                messages.error(request,error)
            return redirect('register')

        
    return render(request,'auth/register.html')


def log_in(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        if not User.objects.filter(username=username).exists():
            messages.info(request,"username is not match!!!")
            return redirect('log_in')
        
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('index')
        
        
    return render(request,'auth/login.html')

def log_out(request):
    logout(request)
    return redirect('log_in')
