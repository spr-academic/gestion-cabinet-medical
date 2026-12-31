from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView

from .models import Doctor, Patient


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}", content_type="text/plain; charset=utf-8")


class ListMedecin(ListView):
    queryset = Doctor.objects.prefetch_related("specialities").order_by("username")
    template_name = "cabinet/medecins.html"
    context_object_name = "doctors"


def DetailMedecin(request, matricule):
    doctor = get_object_or_404(Doctor, registration_number=matricule)
    appointments = doctor.appointment_set.select_related("patient")
    return render(request, "cabinet/medecin.html", {"doctor": doctor, "appointments": appointments})


class ListPatient(ListView):
    queryset = Patient.objects.order_by("last_name", "first_name", "username")
    template_name = "cabinet/patients.html"
    context_object_name = "patients"
