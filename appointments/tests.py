from io import StringIO
from secrets import token_urlsafe

from django.test import Client, TestCase
from django.core.management import call_command

from cabinet.models import User
from .models import Appointment


class AppointmentTests(TestCase):
    def setUp(self):
        call_command("seed_demo", stdout=StringIO())
        self.rdv = Appointment.objects.first()
        self.base = f"/rdv/{self.rdv.patient.user_ptr_id}/"
        self.row = self.base + str(self.rdv.pk) + "/"

    def test_lists_and_details(self):
        self.assertContains(self.client.get("/patients/"), self.base)
        self.assertContains(self.client.get(self.base), self.row)
        self.assertContains(self.client.get("/rdv/"), f"/rdv/detail/{self.rdv.pk}/")
        self.assertContains(self.client.get(self.row), "Aucune ordonnance")
        self.assertEqual(self.client.get(f"/rdv/999/{self.rdv.pk}/").status_code, 404)
        for status in ("en-attente", "confirme", "annule"):
            self.assertEqual(self.client.get(f"/rdv/rendez-vous/{status}/").status_code, 200)
        for status in ("inconnu", "Confirme", "confirmetruc", "confirme/extra"):
            self.assertEqual(self.client.get(f"/rdv/rendez-vous/{status}/").status_code, 404)

    def test_edit(self):
        url = self.row + "modifier/"
        data = {"scheduled_at": "2040-01-02 10:00", "reason": "changed", "status": "confirmed"}
        self.assertRedirects(self.client.post(url, data), self.base)
        self.rdv.refresh_from_db()
        self.assertEqual(self.rdv.reason, "changed")
        self.assertEqual(self.rdv.status, Appointment.Status.PENDING)
        self.rdv.status = Appointment.Status.CONFIRMED
        self.rdv.save()
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_cancel(self):
        url = self.row + "annuler/"
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertEqual(Client(enforce_csrf_checks=True).post(url).status_code, 403)
        self.assertRedirects(self.client.post(url), self.base)
        self.rdv.refresh_from_db()
        self.assertEqual(self.rdv.status, Appointment.Status.CANCELLED)
        self.assertContains(self.client.get(self.base), "disabled")

    def test_delete(self):
        url = self.row + "supprimer/"
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.post(url.replace(self.base, "/rdv/999/")).status_code, 404)
        self.assertRedirects(self.client.post(url), "/patients/")
        self.assertFalse(Appointment.objects.filter(pk=self.rdv.pk).exists())

    def test_booking(self):
        url = self.base + "nouveau/"
        data = {
            "doctor": self.rdv.doctor_id,
            "scheduled_at": "2040-01-03 10:00",
            "reason": "new",
            "patient": 999,
            "status": "confirmed",
        }
        self.assertRedirects(self.client.post(url, data), self.base)
        created = Appointment.objects.get(reason="new")
        self.assertEqual(created.patient, self.rdv.patient)
        self.assertEqual(created.status, Appointment.Status.PENDING)
        self.assertEqual(self.client.post(url, data).status_code, 200)
        data["scheduled_at"] = "2000-01-01 10:00"
        self.assertEqual(self.client.post(url, data).status_code, 200)
        self.assertEqual(Appointment.objects.count(), 11)

    def test_demo_permissions(self):
        call_command("seed_demo", stdout=StringIO())
        self.assertEqual(Appointment.objects.count(), 10)
        secretary = User.objects.get(username="secretaire1")
        password = token_urlsafe()
        secretary.set_password(password)
        secretary.save(update_fields=["password"])
        response = self.client.post("/admin/login/", {
            "username": secretary.username,
            "password": password,
            "next": "/admin/",
        })
        self.assertRedirects(response, "/admin/")
        self.assertEqual(self.client.get("/admin/").wsgi_request.user, secretary)
        self.assertSetEqual(secretary.get_all_permissions(), {
            "appointments.view_appointment",
            "appointments.add_appointment",
            "appointments.change_appointment",
            "cabinet.view_doctor",
            "cabinet.view_patient",
            "cabinet.view_speciality",
        })

        admin = User.objects.create_superuser(username="admin", email="admin@example.org", password=None)
        url = "/admin/appointments/appointment/"
        for user, delete_status in [(secretary, 403), (admin, 200)]:
            with self.subTest(username=user.username):
                if user == admin:
                    self.client.force_login(admin)
                listing = self.client.get(url)
                self.assertContains(listing, "confirm_appointments")
                self.assertContains(listing, "cancel_appointments")
                self.assertEqual(b"delete_selected" in listing.content, user.is_superuser)
                self.assertEqual(self.client.get(url + "add/").status_code, 200)
                self.assertEqual(self.client.get(f"{url}{self.rdv.pk}/change/").status_code, 200)
                self.assertEqual(self.client.get(f"{url}{self.rdv.pk}/delete/").status_code, delete_status)
