from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import CustomUser

# Create your views here.
def user_login(request):
    if request.method == "POST":
        user_input = request.POST.get('user_input')
        password = request.POST.get('password')
        
        try:
            user_info = CustomUser.objects.get(email = user_input)
            username = user_info.username 
            
        except CustomUser.DoesNotExist:
            username = user_input 
        
        user = authenticate(request, username=username, password = password)

        if user is not None: 
            login(request, user)
            messages.success(request,'Login Sucessfull')
            return redirect('home')
        else:
            messages.error(request, "Invalid Username/Email or Password!")
            return redirect('login')    
        
        
    return render(request, 'auth/login.html')


def register(request):
    
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        role = request.POST.get('role')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        profile_image = request.FILES.get('image')
        
        if CustomUser.objects.filter(username = username).exists():
            messages.error(request, "User already exists!")
            
        if CustomUser.objects.filter(email = email).exists():
            messages.error(request, "Email already exists!")    
        
        if password != confirm_password:
            messages.error(request, 'Passwords are not match!')
    
        CustomUser.objects.create_user(
            first_name = first_name,
            last_name = last_name,
            username = username,
            email = email,
            role = role,
            password = password,
            profile_img = profile_image
        )
        messages.success(request, "Registration Successful!")
        return redirect('login')
    
    
    return render(request, 'auth/register.html')

@login_required
def profile(request, username):
    
    return render(request,'profile/profile.html')




def user_logout(request):
    
    logout(request)
    messages.success(request, 'Logout Successful!')
    
    return redirect('login')