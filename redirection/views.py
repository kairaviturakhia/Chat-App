from django.shortcuts import render,redirect,HttpResponse

# Create your views here.

def redirect1(request):
    if 'email' not in request.session:
        return redirect('/auth/login')
    
    else:
        return redirect('/chat/')
