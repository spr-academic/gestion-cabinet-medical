from datetime import date, timedelta

from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from appointments.models import Appointment
from cabinet.models import Doctor, Patient, Speciality, User


class Command(BaseCommand):
    help = "Créer les données fictives et les permissions du cabinet de démonstration."

    @transaction.atomic
    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name="Secrétaires")
        permissions = [
            Permission.objects.get(content_type__app_label=app, codename=code)
            for app, code in [
                ("appointments", "view_appointment"),
                ("appointments", "add_appointment"),
                ("appointments", "change_appointment"),
                ("cabinet", "view_doctor"),
                ("cabinet", "view_patient"),
                ("cabinet", "view_speciality"),
            ]
        ]
        if created:
            group.permissions.set(permissions)
        elif set(group.permissions.all()) != set(permissions):
            raise CommandError("Vérifiez les permissions du groupe Secrétaires existant.")

        secretary, new = User.objects.get_or_create(
            username="secretaire1", defaults={"email": "secretaire1@example.org", "is_staff": True}
        )
        if new:
            secretary.set_unusable_password()
            secretary.save()
            secretary.groups.add(group)
        elif not secretary.is_staff or secretary.is_superuser or not secretary.groups.filter(pk=group.pk).exists():
            raise CommandError("Vérifiez le compte secretaire1 existant.")

        start = timezone.now().replace(minute=0, second=0, microsecond=0) + timedelta(days=1)
        for i, name in enumerate(["Cardiologie", "Pédiatrie", "Dermatologie", "Neurologie", "Radiologie"]):
            speciality, _ = Speciality.objects.get_or_create(name=name)
            doctor, _ = Doctor.objects.get_or_create(
                username=f"demo_doctor_{i}", email=f"doctor{i}@example.org",
                registration_number=f"DM{i:04d}", phone_number=f"2100000{i}",
                first_name="Camille", last_name=f"Exemple {i}", defaults={"password": "!"},
            )
            doctor.specialities.add(speciality)
            patient, _ = Patient.objects.get_or_create(
                username=f"demo_patient_{i}", email=f"patient{i}@example.org",
                national_id=f"9800000{i}", phone_number=f"2200000{i}",
                first_name="Sam", last_name=f"Démo {i}", birth_date=date(1990+i, 1, 1),
                defaults={"password": "!"},
            )
            for j in range(2):
                Appointment.objects.get_or_create(
                    doctor=doctor, patient=patient, reason=f"Consultation fictive {j+1}",
                    defaults={
                        "scheduled_at": start + timedelta(days=i, hours=j),
                        "status": Appointment.Status.values[(i+j) % 3],
                    },
                )
        self.stdout.write("Démonstration prête. Pour définir le mot de passe : manage.py changepassword secretaire1")
