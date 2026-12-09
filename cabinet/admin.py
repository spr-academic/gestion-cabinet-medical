from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm

from appointments.admin import AppointmentInline
from .models import Doctor, Patient, Speciality


admin.site.register(Speciality)


class PatientCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = ("username", "email", "national_id", "phone_number", "birth_date")


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    add_form = PatientCreationForm
    add_fieldsets = (
        (None, {"fields": add_form.Meta.fields + ("password1", "password2")}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Patient", {"fields": ("national_id", "phone_number", "birth_date")}),
    )
    search_fields = ("last_name", "first_name", "national_id")
    inlines = (AppointmentInline,)

    def get_readonly_fields(self, request, obj=None):
        return ("national_id",) if obj else ()


class DoctorCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Doctor
        fields = ("username", "email", "registration_number", "phone_number", "specialities")


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    add_form = DoctorCreationForm
    add_fieldsets = (
        (None, {"fields": add_form.Meta.fields + ("password1", "password2")}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Médecin", {"fields": ("registration_number", "phone_number", "specialities")}),
    )
    search_fields = ("last_name", "first_name", "registration_number")
    filter_horizontal = UserAdmin.filter_horizontal + ("specialities",)

    def get_readonly_fields(self, request, obj=None):
        return ("registration_number",) if obj else ()
