from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import AdminUserCreationForm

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


class RoleAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientAdmin(RoleAdmin):
    list_display = ("last_name", "first_name", "national_id", "phone_number", "birth_date")
    ordering = ("last_name",)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone_number", "birth_date")}),
    )
    search_fields = ("last_name", "first_name", "national_id")
    inlines = (AppointmentInline,)

    def get_readonly_fields(self, request, obj=None):
        return ("national_id",) if obj else ()


@admin.register(Doctor)
class DoctorAdmin(RoleAdmin):
    list_display = ("last_name", "first_name", "registration_number", "phone_number")
    list_filter = ("specialities",)
    ordering = ("last_name",)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("registration_number", "phone_number", "specialities")}),
    )
    search_fields = ("last_name", "first_name", "registration_number")
    filter_horizontal = ("specialities",)

    def get_readonly_fields(self, request, obj=None):
        return ("registration_number",) if obj else ()
