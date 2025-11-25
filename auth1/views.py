from django.shortcuts import redirect, render
from .models import *
from django.contrib import messages


# Create your views here.

def login(request):
    if request.method=="POST":
        email=request.POST.get('email')
        password=request.POST.get('password')

        try:
            user=Users.objects.get(email=email)
            if user:
                if not user.isactive:

                    messages.error(request,"Some Unusual Activity happend to your account so we have blocked your account....")
                    return redirect('/auth/login')
                
                islogin=user.check_password(password)
                
                if islogin:
                    request.session['email']=email
                    request.session['username']=user.username
                    
                    return redirect('/')
                else:
                    messages.error(request,"Invalid Password...")

    
        except Users.DoesNotExist:
            messages.error(request,'Email Does Not Exist...')
            return redirect('/auth/login')

    return render(request,"login.html")

def signup(request):
    if request.method=="POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        name=request.POST.get('name')

        user=Users(name=name,username=username,email=email)
        user.set_password(password)
        user.save()

        print("User Created")
        messages.success(request,"User Created successfully")

        return redirect('/auth/login')
    
    return render(request,"signup.html")

def logout(request):
    if 'email' in request.session:
        request.session.pop('email')
        request.session.flush()

        return redirect('/')
