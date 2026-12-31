from django.shortcuts import get_object_or_404, render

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
    return render(request, "appointments/liste.html", {"appointments": appointments, "title": "Mes rendez-vous"})


def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(
        Appointment.objects.select_related("doctor", "patient"),
        pk=rdv_id, patient__user_ptr_id=patient_id,
    )
    return render(request, "appointments/detail.html", {"rdv": rdv})
