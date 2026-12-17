from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("customer/register/", views.customer_register, name="customer-register"),
    path("cinema/register/", views.cinema_register, name="cinema-register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("cinema/dashboard/", views.cinema_dashboard, name="cinema-dashboard"),
    path("customer/dashboard/", views.customer_dashboard, name="customer-dashboard"),
    path("customer/profile/", views.customer_profile, name="customer-profile"),
    path("customer/profile/update/", views.customer_profile_update,name="customer-profile-update"),
]