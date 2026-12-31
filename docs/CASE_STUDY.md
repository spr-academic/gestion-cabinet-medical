# Case Study

**Medical Practice Appointment Management**

*Academic Year 2026–2027*

**Source:** [Original case study](https://docs.google.com/document/d/1g2IsbJFlF6IzqiRNFdevKbZ-xoR8TJ7S/edit)

This guide follows the final nine-page assignment using the names and URLs in this repository. The introduction mentions Django REST Framework. The numbered exercises cover the admin and front office through exercise 15. The REST API remains outside the implemented exercises.

## I. Project setup

Use Python 3.12 and Django 5.2. The project package is `config`. The `cabinet` app manages accounts and specialties. The `appointments` app manages appointments. See [installation](../README.md) for environment setup.

## II. Models and database

- [Account models](../cabinet/models.py): `User` extends `AbstractUser` with unique email. Doctors and patients inherit their user ID. Registration numbers are unique and six characters long. National IDs are unique and eight digits long. Phone numbers have eight digits. Birth dates must precede today.
- Doctors can have multiple specialties, and each specialty can have multiple doctors.
- [Appointment model](../appointments/models.py): each appointment connects one doctor and one patient. It stores a reason, scheduled time, duration (default 30 minutes), status, optional prescription PDF and timestamps. New and rescheduled visits must be in the future. A doctor cannot have two appointments at the same time. An unchanged past visit can receive a prescription.

Run `uv run python manage.py showmigrations cabinet appointments` to check the local schema. The class database is `3A3.sqlite3`.

## III. Django administration

1. Open `/admin/` as superuser. Show specialties, doctors, patients and the appointment history on a patient record.
2. Open the appointment list. Search by patient or doctor, sort by date, and filter by status, doctor and period. Demonstrate today's, this week's and upcoming appointments.
3. Add a temporary appointment, edit its duration, confirm it and cancel it using the bulk actions. Open the deletion confirmation and remove only the temporary record.
4. Sign in as `secretaire1` in a private window. The secretary can view, add and change appointments, including confirmation and cancellation. Doctors, patients and specialties are read-only. Deletion and user/group administration are unavailable.

See [dashboard setup](ADMIN_DASHBOARD.md) for sample data and local password setup. The exercise requires at least five specialties, five doctors, five patients and ten appointments.

## IV. Front-office views

Examples use local demo IDs. On a new database, follow the links from the lists to find valid records.

1. [Project routing](../config/urls.py) includes [cabinet](../cabinet/urls.py) at the root and [appointments](../appointments/urls.py) under `/rdv/`.
2. Open `/bonjour/3A3/` and change the class in the URL.
3. Open `/medecins/` for doctors ordered by username with their specialties. Exercise 8 replaces the original function with a ListView.
4. Open `/medecins/DR0001/` for a doctor's patients and appointments. An unknown registration returns 404.
5. Filter appointments at `/rdv/rendez-vous/confirme/`. The other accepted values are `en-attente` and `annule`.
6. Try `/rdv/rendez-vous/Confirme/` and `/rdv/rendez-vous/confirme/extra/`. Both must return 404.
7. Open `/rdv/2/1/` to see the prescription link or the empty message. An appointment belonging to another patient returns 404 on this patient-specific route.

## V. Generic views and forms

8. Show the doctor ListView in [cabinet/views.py](../cabinet/views.py) and its template and context name.
9. Open `/patients/` and choose **Mes rendez-vous**. The table shows visits in chronological order with date, doctor, duration and status. An unknown patient returns 404.
10. **Modifier** changes only the date and reason of a pending appointment. Confirmed and cancelled appointments cannot be edited here.
11. **Annuler** submits a CSRF-protected POST. The cancelled row remains visible with its button disabled.
12. **Supprimer** opens a confirmation page. Confirming returns to the patient list.
13. Open `/rdv/` for the generic list of all appointments.
14. Follow **Détails** to `/rdv/detail/1/` for the generic detail view.
15. From a patient table, use **Prendre rendez-vous** at `/rdv/2/nouveau/`. Choose a doctor, future time and reason. The URL supplies the patient and the initial status is pending.

For a live demonstration, book a temporary visit first, then edit, cancel and delete that same visit. See [appointment views](../appointments/views.py) and the [route guide](VIEWS.md).
