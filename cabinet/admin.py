from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import AdminUserCreationForm, UserCreationForm

from appointments.admin import AppointmentInline
from .models import Doctor, Patient, Speciality, User


@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


class CabinetUserCreationForm(AdminUserCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email")


@admin.register(User)
class CabinetUserAdmin(UserAdmin):
    add_form = CabinetUserCreationForm
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {"fields": ("first_name", "last_name", "email")}),
    )


class PatientCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = ("username", "email", "national_id", "phone_number", "birth_date")


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    list_display = ("last_name", "first_name", "national_id", "phone_number", "birth_date")
    ordering = ("last_name",)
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
    list_display = ("last_name", "first_name", "registration_number", "phone_number")
    list_filter = ("specialities",)
    ordering = ("last_name",)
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
