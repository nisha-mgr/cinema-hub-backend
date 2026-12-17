from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("customer/register/", views.customer_register, name="customer-register"),
    path("cinema/register/", views.cinema_register, name="cinema-register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("cinema/dashboard/", views.cinema_dashboard, name="cinema-dashboard"),
]