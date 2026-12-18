from django import forms
from .models import CinemaApplication


class CinemaApplicationForm(forms.ModelForm):

    class Meta:
        model = CinemaApplication
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        status = cleaned_data.get("status")
        remarks = cleaned_data.get("remarks")

        if status == "rejected" and not remarks:
            self.add_error("remarks", "Remarks are required when rejecting an application.")

        return cleaned_data