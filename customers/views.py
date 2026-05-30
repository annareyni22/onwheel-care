from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Customer
from django.contrib import messages


from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from .models import Customer

def show_account(request):
    context = {}

    if request.method == "POST":
        if 'register' in request.POST:
            context['register'] = True
            username = request.POST.get('username')
            password = request.POST.get('password')
            email = request.POST.get('email')
            address = request.POST.get('address')
            phone = request.POST.get('phone')

            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists.")
            else:
                try:
                    user = User.objects.create_user(
                        username=username,
                        password=password,
                        email=email
                    )

                    Customer.objects.create(
                        name=username,
                        user=user,
                        phone=phone,
                        address=address
                    )

                    messages.success(request, "Registration successful. Please login.")
                    context['register'] = False  # Switch to login view after registration
                except Exception as e:
                    messages.error(request, "An error occurred during registration.")

        elif 'login' in request.POST:
            context['register'] = False
            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password.")

    return render(request, 'account.html', context)


def signout(request):
    logout(request)
    return redirect('home')