from django.urls import path

from . import views

app_name = "cabinet"
urlpatterns = [
    path("patients/", views.ListPatient.as_view(), name="liste_patients"),
    path("bonjour/<str:classe>/", views.bonjour, name="bonjour"),
    path("medecins/", views.ListMedecin.as_view(), name="liste_medecins"),
    path("medecins/<str:matricule>/", views.DetailMedecin, name="detail_medecin"),
]
