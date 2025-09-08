from django.shortcuts import render ,redirect
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth import authenticate ,login
from django.contrib import messages


# Create your views here.
class Register(View):
    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        
        error_messages = {}
       
        if not username:
            error_messages['username'] = "Username is required."
        if not email:
            error_messages['email'] = "Email is required."
        if not password:
            error_messages['password'] = "Password is required."
        if not confirm_password:
            error_messages['confirm_password'] = "Confirm Password is required."
        
        if email and '@' not in email:
            error_messages['email'] = "Enter a valid email address."
      
        if email and User.objects.filter(email=email).exists():
            error_messages['email'] = "Email is already registered."

       
        if username and User.objects.filter(username=username).exists():
            error_messages['username'] = "Username is already taken."

    
        if password and len(password) < 6:
            error_messages['password'] = "Password must be at least 6 characters long."

        if password and confirm_password and password != confirm_password:
            error_messages['confirm_password'] = "Passwords do not match."

       
        if error_messages:
            for key, value in error_messages.items():
                messages.error(request, value)
            return render(request, 'register.html', {'error_messages': error_messages})

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Registration successful! Please login.")
        return redirect('/')


class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        error_messages = {}

        if not email:
            error_messages['email'] = "Email is required."
        if not password:
            error_messages['password'] = "Password is required."

        if email and '@' not in email:
            error_messages['email'] = "Enter a valid email address."

        if error_messages:
            for key, value in error_messages.items():
                messages.error(request, value)
            return render(request, 'login.html', {'error_messages': error_messages})

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Email is not registered.")
            return render(request, 'login.html')

        user = authenticate(request, username=user.username, password=password)
        print(user)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            if user.is_superuser:
                return redirect('dashboard1')  # Redirect to admin dashboard
            else:
                return redirect('dashboard2')  # Redirect to regular user dashboard
        else:
            messages.error(request, "Invalid credentials. Please try again.")
            return render(request, 'login.html')

        return render(request, 'login.html')

class Dashboard(View):
    def get(self , request):
        return render(request , 'dashboard1.html')

class Dashboardd(View):
    def get(self , request):
        return render(request , 'dashboard2.html')        
