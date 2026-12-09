# Application back-office

## Accéder au tableau de bord d’administration

Après la configuration du projet décrite dans le [README](../README.md), appliquer les migrations, créer un superutilisateur puis démarrer le serveur.

```bash
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Ouvrir `http://127.0.0.1:8000/admin/` et se connecter avec le compte créé.

## Gestion des patients et des médecins

| Fiche | Création et modification | Recherche |
| --- | --- | --- |
| Patient | Saisir le CIN, le téléphone et la date de naissance. Le CIN devient accessible en lecture seule après la création. Consulter l’historique des rendez-vous directement depuis la fiche. | Nom, prénom ou CIN |
| Médecin | Saisir le matricule de l’ordre et le téléphone. Affecter les spécialités avec le sélecteur à deux colonnes. Le matricule est en lecture seule après la création. | Matricule, nom ou prénom |

Créer les spécialités depuis le tableau de bord. Les formulaires de création des comptes utilisent le mécanisme de hachage des mots de passe de Django.

## Gestion des rendez-vous

La liste affiche 25 rendez-vous par page. Pour chaque médecin, la colonne « Minutes confirmées du médecin aujourd’hui » indique la durée totale de ses rendez-vous confirmés à la date du jour.

- Filtrer selon le statut, le médecin ou la période (« Aujourd’hui », « Cette semaine », « À venir »).
- Sélectionner les rendez-vous puis choisir l’action « Confirmer les rendez-vous sélectionnés » ou « Annuler les rendez-vous sélectionnés ».
- Ouvrir une fiche pour consulter ou modifier le rendez-vous.

| Section du formulaire | Champs |
| --- | --- |
| Participants | Médecin et patient, avec auto-complétion |
| Planification | Date du rendez-vous, durée en minutes et statut |
| Dossier | Motif et ordonnance |
| Suivi | Dates de création et de mise à jour, en lecture seule |
