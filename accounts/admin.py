from django.contrib import admin
from django.db import transaction
from .models import Customer, Cinema, CinemaApplication


admin.site.register(Customer)
admin.site.register(Cinema)


@admin.register(CinemaApplication)
class CinemaApplicationAdmin(admin.ModelAdmin):

    list_display = ("name", "city", "manager", "status")
    list_filter = ("status",)
    search_fields = ("name", "city", "manager__username")

    actions = ["approve_applications", "reject_applications"]

    @admin.action(description="Approve selected applications")
    def approve_applications(self, request, queryset):

        for application in queryset:

            with transaction.atomic():

                Cinema.objects.update_or_create(
                    manager=application.manager,
                    defaults={
                        "name": application.name,
                        "address": application.address,
                        "city": application.city,
                        "phone": application.phone,
                        "email": application.email,
                        "is_active": True,
                    }
                )

                application.status = "approved"
                application.save()

        self.message_user(request, "Selected applications approved successfully.")

    @admin.action(description="Reject selected applications")
    def reject_applications(self, request, queryset):

        queryset.update(status="rejected")

        self.message_user(request, "Selected applications rejected.")