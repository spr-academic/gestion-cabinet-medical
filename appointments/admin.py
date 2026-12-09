from datetime import timedelta

from django.contrib import admin
from django.db.models import IntegerField, OuterRef, Subquery, Sum
from django.db.models.functions import Coalesce
from django.utils import timezone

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


class AppointmentDateFilter(admin.SimpleListFilter):
    title = "date du rendez-vous"
    parameter_name = "period"

    def lookups(self, request, model_admin):
        return (("today", "Aujourd’hui"), ("week", "Cette semaine"), ("future", "À venir"))

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == "today":
            return queryset.filter(scheduled_at__date=today)
        if self.value() == "week":
            monday = today - timedelta(days=today.weekday())
            return queryset.filter(scheduled_at__date__range=(monday, monday + timedelta(days=6)))
        if self.value() == "future":
            return queryset.filter(scheduled_at__gte=timezone.now())
        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("scheduled_at", "doctor", "patient", "status", "duration_minutes", "confirmed_minutes")
    list_filter = ("status", "doctor", AppointmentDateFilter)
    search_fields = (
        "patient__last_name", "patient__national_id",
        "doctor__last_name", "doctor__registration_number",
    )
    ordering = ("-scheduled_at",)
    list_select_related = ("doctor", "patient")
    list_per_page = 25
    autocomplete_fields = ("doctor", "patient")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("scheduled_at", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": readonly_fields}),
    )
    actions = ("confirm_appointments", "cancel_appointments")

    def get_queryset(self, request):
        daily_totals = Appointment.objects.filter(
            doctor_id=OuterRef("doctor_id"),
            scheduled_at__date=timezone.localdate(),
            status=Appointment.Status.CONFIRMED,
        ).order_by().values("doctor_id").annotate(minutes=Sum("duration_minutes"))
        return super().get_queryset(request).annotate(
            daily_minutes=Coalesce(Subquery(daily_totals.values("minutes"), output_field=IntegerField()), 0)
        )

    @admin.display(description="Minutes confirmées du médecin aujourd’hui")
    def confirmed_minutes(self, obj):
        return obj.daily_minutes

    @admin.action(permissions=["change"], description="Confirmer les rendez-vous sélectionnés")
    def confirm_appointments(self, request, queryset):
        queryset.update(status=Appointment.Status.CONFIRMED, updated_at=timezone.now())

    @admin.action(permissions=["change"], description="Annuler les rendez-vous sélectionnés")
    def cancel_appointments(self, request, queryset):
        queryset.update(status=Appointment.Status.CANCELLED, updated_at=timezone.now())
