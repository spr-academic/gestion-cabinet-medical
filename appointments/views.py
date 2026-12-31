from django.views.decorators.http import require_POST
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.shortcuts import get_object_or_404, redirect, render

from cabinet.models import Patient
from .models import Appointment


def appointments_by_status(request, status):
    statuses = {
        "en-attente": Appointment.Status.PENDING,
        "confirme": Appointment.Status.CONFIRMED,
        "annule": Appointment.Status.CANCELLED,
    }
    appointments = Appointment.objects.filter(status=statuses[status]).select_related("doctor", "patient")
    return render(request, "appointments/liste.html", {"appointments": appointments, "title": "Rendez-vous par statut"})


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, user_ptr_id=patient_id)
    appointments = patient.appointment_set.select_related("doctor", "patient")
    return render(request, "appointments/liste.html", {"appointments": appointments, "title": "Mes rendez-vous", "patient": patient})


def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(
        Appointment.objects.select_related("doctor", "patient"),
        pk=rdv_id, patient__user_ptr_id=patient_id,
    )
    return render(request, "appointments/detail.html", {"rdv": rdv})


class ListRdv(ListView):
    queryset = Appointment.objects.select_related("doctor", "patient")
    template_name = "appointments/liste.html"
    context_object_name = "appointments"
    extra_context = {"title": "Tous les rendez-vous"}


class FicheRdv(DetailView):
    queryset = Appointment.objects.select_related("doctor", "patient")
    template_name = "appointments/detail.html"
    context_object_name = "rdv"


class PatientAppointmentMixin:
    def get_queryset(self):
        return Appointment.objects.filter(patient__user_ptr_id=self.kwargs["patient_id"])

    def get_success_url(self):
        return reverse("appointments:mes_rdv", args=[self.kwargs["patient_id"]])


class UpdateRdv(PatientAppointmentMixin, UpdateView):
    fields = ("scheduled_at", "reason")
    template_name = "appointments/form.html"
    extra_context = {"title": "Modifier le rendez-vous"}

    def get_queryset(self):
        return super().get_queryset().filter(status=Appointment.Status.PENDING)


@require_POST
def cancel_rdv(request, patient_id, pk):
    rdv = get_object_or_404(Appointment, pk=pk, patient__user_ptr_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=["status", "updated_at"])
    return redirect("appointments:mes_rdv", patient_id)


class DeleteRdv(PatientAppointmentMixin, DeleteView):
    template_name = "appointments/confirm_delete.html"
    success_url = reverse_lazy("cabinet:liste_patients")

    def get_success_url(self):
        return self.success_url


class PrendreRdv(PatientAppointmentMixin, CreateView):
    model = Appointment
    fields = ("doctor", "scheduled_at", "reason")
    template_name = "appointments/form.html"
    extra_context = {"title": "Prendre rendez-vous"}

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, user_ptr_id=kwargs["patient_id"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.patient = self.patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)
