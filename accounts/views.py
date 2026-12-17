
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import Customer, Cinema, CinemaApplication


def customer_register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone = request.POST.get("phone")

        if User.objects.filter(username=username).exists():
            return render(request, "customer_register.html", {
                "error": "Username already exists."
            })

        if User.objects.filter(email=email).exists():
            return render(request, "customer_register.html", {
                "error": "Email already exists."
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Customer.objects.create(
            user=user,
            phone=phone
        )

        login(request, user)

        return redirect("customer-dashboard")

    return render(request, "customer_register.html")


def cinema_register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        name = request.POST.get("name")
        address = request.POST.get("address")
        city = request.POST.get("city")
        phone = request.POST.get("phone")
        cinema_email = request.POST.get("cinema_email")

        if User.objects.filter(username=username).exists():
            return render(request, "cinema_register.html", {
                "error": "Username already exists."
            })

        if User.objects.filter(email=email).exists():
            return render(request, "cinema_register.html", {
                "error": "Email already exists."
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        CinemaApplication.objects.create(
            name=name,
            address=address,
            city=city,
            phone=phone,
            email=cinema_email,
            manager=user
        )

        return redirect("login")

    return render(request, "cinema_register.html")


def home(request):

    return render(request, "home.html")


def user_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # Admin
            if user.is_superuser or user.is_staff:
                return redirect("/admin/")

            # Approved Cinema Manager
            cinema = Cinema.objects.filter(
                manager=user,
                is_active=True
            ).first()

            if cinema:
                return redirect("cinema-dashboard")

            # Pending or Rejected Manager
            application = CinemaApplication.objects.filter(
                manager=user
            ).first()

            if application:
                return redirect("cinema-dashboard")

            # Customer
            return redirect("customer-dashboard")

        else:
            return render(request, "login.html", {
                "error": "Invalid username or password."
            })

    return render(request, "login.html")


def user_logout(request):

    logout(request)

    return redirect("home")


@login_required
def cinema_dashboard(request):

    cinema = Cinema.objects.filter(
        manager=request.user,
        is_active=True
    ).first()

    if cinema:
        return render(request, "cinema/dashboard.html", {
            "cinema": cinema
        })

    application = CinemaApplication.objects.filter(
        manager=request.user
    ).first()

    if application:
        return render(request, "cinema/status.html", {
            "application": application
        })

    return redirect("home")


@login_required
def customer_dashboard(request):

    customer = Customer.objects.filter(
        user=request.user
    ).first()

    if customer:
        return render(request, "customer/dashboard.html", {
            "customer": customer
        })

    return redirect("home")


@login_required
def customer_profile(request):

    customer = Customer.objects.filter(
        user=request.user
    ).first()

    if customer:
        edit = request.GET.get("edit") == "true"

        return render(request, "customer/profile.html", {
            "customer": customer,
            "edit": edit
        })

    return redirect("home")


@login_required
def customer_profile_update(request):

    customer = Customer.objects.filter(
        user=request.user
    ).first()

    if not customer:
        return redirect("home")

    if request.method == "POST":

        email = request.POST.get("email")
        phone = request.POST.get("phone")

        if User.objects.filter(email=email).exclude(
            id=request.user.id
        ).exists():

            return render(request, "customer/profile.html", {
                "customer": customer,
                "error": "Email already exists.",
                "edit": True
            })

        request.user.email = email
        request.user.save()

        customer.phone = phone
        customer.save()

        return redirect("customer-profile")

    return redirect("customer-profile")