from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Doctor


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}", content_type="text/plain; charset=utf-8")


def ListMedecin(request):
    doctors = Doctor.objects.all().prefetch_related("specialities").order_by("username")
    return render(request, "cabinet/medecins.html", {"doctors": doctors})


def DetailMedecin(request, matricule):
    doctor = get_object_or_404(Doctor, pk=matricule)
    appointments = doctor.appointment_set.select_related("patient")
    return render(request, "cabinet/medecin.html", {"doctor": doctor, "appointments": appointments})
