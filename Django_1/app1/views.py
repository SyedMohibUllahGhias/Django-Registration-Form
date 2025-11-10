from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import cache_control
# Create your views here.

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
@login_required(login_url='login')
def homepage(request):
    user = request.user   # gets the currently logged-in user
    usern=request.user.username
    return render(request, 'home.html', {'user': user})

def loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password1=request.POST.get('password')
        user=authenticate(request,username=username,password=password1)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            return HttpResponse("Username NOT Found Please Enter Valide User")
    return render (request,'login.html')

def registrationpage(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        cpassword=request.POST.get('cpassword')
        if password!=cpassword:
            return HttpResponse("Password is Not Same\n Password not equal to Confirm Password")
        my_user=User.objects.create_user(uname,email,password)
        my_user.save()
        return redirect('login')

    return render (request,'register.html')

def logoutpage(request):
    logout(request)
    return redirect('login')

def frontpage(request):
    return render (request,'frontpage.html')

def password_success(request):
    return render (request,'home.html')
