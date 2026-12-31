from django.db import migrations, models


def copy_links(apps, schema_editor):
    rows = apps.get_model("appointments", "Appointment").objects.using(schema_editor.connection.alias)
    for row in rows.select_related("doctor", "patient").iterator():
        rows.filter(pk=row.pk).update(
            new_doctor_id=row.doctor.user_ptr_id,
            new_patient_id=row.patient.user_ptr_id,
        )
    for row in rows.select_related("new_doctor", "new_patient").iterator():
        if (row.new_doctor.registration_number, row.new_patient.national_id) != (row.doctor_id, row.patient_id):
            raise ValueError(f"Appointment {row.pk} changed participants")


class Migration(migrations.Migration):
    dependencies = [("appointments", "0003_french_status_labels")]
    operations = [
        migrations.AddField(
            model_name="appointment", name="new_doctor",
            field=models.ForeignKey(to="cabinet.doctor", to_field="user_ptr", null=True,
                                    related_name="+", on_delete=models.PROTECT),
        ),
        migrations.AddField(
            model_name="appointment", name="new_patient",
            field=models.ForeignKey(to="cabinet.patient", to_field="user_ptr", null=True,
                                    related_name="+", on_delete=models.PROTECT),
        ),
        migrations.RunPython(copy_links),
        migrations.RemoveConstraint("appointment", "unique_doctor_appointment_time"),
        migrations.RemoveField("appointment", "doctor"),
        migrations.RemoveField("appointment", "patient"),
        migrations.RenameField("appointment", "new_doctor", "doctor"),
        migrations.RenameField("appointment", "new_patient", "patient"),
        migrations.AlterField(
            model_name="appointment", name="doctor",
            field=models.ForeignKey(to="cabinet.doctor", to_field="user_ptr", on_delete=models.PROTECT),
        ),
        migrations.AlterField(
            model_name="appointment", name="patient",
            field=models.ForeignKey(to="cabinet.patient", to_field="user_ptr", on_delete=models.PROTECT),
        ),
        migrations.AddConstraint(
            model_name="appointment",
            constraint=models.UniqueConstraint(fields=["doctor", "scheduled_at"], name="unique_doctor_appointment_time"),
        ),
    ]
