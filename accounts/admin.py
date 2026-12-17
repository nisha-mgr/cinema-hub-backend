from django.contrib import admin
from .models import Customer, Cinema, CinemaApplication

admin.site.register(Customer)
admin.site.register(Cinema)
admin.site.register(CinemaApplication)