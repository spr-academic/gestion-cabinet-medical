from django.contrib import admin

from .models import Appointment


class AppointmentInline(admin.TabularInline):
    model = Appointment
    fields = ("scheduled_at", "doctor", "duration_minutes", "status")
    readonly_fields = fields
    extra = 0
    can_delete = False
    show_change_link = True

    def has_add_permission(self, request, obj=None):
        return False
