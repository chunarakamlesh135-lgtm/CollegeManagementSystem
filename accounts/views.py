from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout 
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login Successful!')
            return redirect('faculty_dashboard')

        else:
            messages.error(request, 'Invalid Username or Password')
            return render(request, 'accounts/login.html')

    return render(request, 'accounts/login.html')

def user_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('user_login')

def user_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Registration Successful!')
            return redirect('user_login')
    else:
        form = UserCreationForm()

    return render(request, 'accounts/register.html', {'form': form})