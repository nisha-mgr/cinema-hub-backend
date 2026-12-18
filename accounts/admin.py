from django.contrib import admin
from django.db import transaction
from .models import Customer, Cinema, CinemaApplication
from django.core.mail import send_mail
from .forms import CinemaApplicationForm

admin.site.register(Customer)
admin.site.register(Cinema)


@admin.register(CinemaApplication)
class CinemaApplicationAdmin(admin.ModelAdmin):

    form = CinemaApplicationForm
    list_display = ("name", "city", "manager", "status")
    list_filter = ("status",)
    search_fields = ("name", "city", "manager__username")

    fields = (
        "name",
        "address",
        "city",
        "phone",
        "email",
        "manager",
        "status",
        "remarks",
    )

    actions = ["approve_applications"]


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


    def save_model(self, request, obj, form, change):

        old_status = None

        if change:
            old_application = CinemaApplication.objects.get(pk=obj.pk)
            old_status = old_application.status

        super().save_model(request, obj, form, change)

        if old_status != "rejected" and obj.status == "rejected":

            send_mail(
                subject="Cinema Application Rejected - CinemaHUB",
                message=(
                    f"Hello {obj.manager.username},\n\n"
                    f"Your cinema application for {obj.name} has been rejected.\n\n"
                    f"Reason: {obj.remarks or 'No remarks provided.'}\n\n"
                    "Thank you for your interest in CinemaHUB."
                ),
                from_email=None,
                recipient_list=[obj.manager.email],
                fail_silently=False,
            )