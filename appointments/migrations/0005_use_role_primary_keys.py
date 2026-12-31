from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("appointments", "0004_link_users"),
        ("cabinet", "0002_user_primary_keys"),
    ]
    operations = [
        migrations.AlterField(
            model_name="appointment", name="doctor",
            field=models.ForeignKey(to="cabinet.doctor", on_delete=models.PROTECT),
        ),
        migrations.AlterField(
            model_name="appointment", name="patient",
            field=models.ForeignKey(to="cabinet.patient", on_delete=models.PROTECT),
        ),
    ]
