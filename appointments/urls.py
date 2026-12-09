from django.urls import path, re_path

from . import views

app_name = "appointments"
urlpatterns = [
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.appointments_by_status, name="par_statut"),
    path("<int:patient_id>/", views.MesRdv, name="mes_rdv"),
    path("<int:patient_id>/<int:rdv_id>/", views.DetailRdv, name="detail_rdv"),
]
