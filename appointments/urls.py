from django.urls import path, re_path

from . import views

app_name = "appointments"
urlpatterns = [
    path("<int:patient_id>/nouveau/", views.PrendreRdv.as_view(), name="nouveau"),
    path("<int:patient_id>/<int:pk>/supprimer/", views.DeleteRdv.as_view(), name="supprimer"),
    path("<int:patient_id>/<int:pk>/annuler/", views.cancel_rdv, name="annuler"),
    path("<int:patient_id>/<int:pk>/modifier/", views.UpdateRdv.as_view(), name="modifier"),
    path("", views.ListRdv.as_view(), name="liste_rdv"),
    path("detail/<int:pk>/", views.FicheRdv.as_view(), name="fiche_rdv"),
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.appointments_by_status, name="par_statut"),
    path("<int:patient_id>/", views.MesRdv, name="mes_rdv"),
    path("<int:patient_id>/<int:rdv_id>/", views.DetailRdv, name="detail_rdv"),
]
