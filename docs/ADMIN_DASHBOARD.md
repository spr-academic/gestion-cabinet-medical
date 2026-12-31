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

- Rechercher par nom ou CIN du patient, ou par nom ou matricule du médecin.
- Les rendez-vous les plus récents s’affichent en premier.
- Filtrer selon le statut, le médecin ou la période (« Aujourd’hui », « Cette semaine », « À venir »).
- Sélectionner les rendez-vous puis choisir l’action « Confirmer les rendez-vous sélectionnés » ou « Annuler les rendez-vous sélectionnés ».
- Ouvrir une fiche pour consulter ou modifier le rendez-vous.

| Section du formulaire | Champs |
| --- | --- |
| Participants | Médecin et patient, avec auto-complétion |
| Planification | Date du rendez-vous, durée en minutes et statut |
| Dossier | Motif et ordonnance |
| Suivi | Dates de création et de mise à jour, en lecture seule |

## Groupe Secrétaires

Pour préparer la démonstration locale, exécuter `uv run python manage.py migrate`, puis `uv run python manage.py seed_demo`. Définir le mot de passe avec `uv run python manage.py changepassword secretaire1`. Le compte est créé sans mot de passe utilisable. La commande ajoute cinq spécialités, cinq médecins, cinq patients et dix rendez-vous fictifs. Pour créer le groupe et le compte manuellement, suivre les étapes ci-dessous.

Dans « Groupes », créer le groupe « Secrétaires » avec les permissions suivantes.

| Modèle | Permissions |
| --- | --- |
| Rendez-vous (`Appointment`) | Voir, ajouter et modifier |
| Médecin (`Doctor`) | Voir |
| Patient (`Patient`) | Voir |
| Spécialité (`Speciality`) | Voir |

Dans « Utilisateurs », créer `secretaire1` avec un mot de passe choisi localement. Rouvrir sa fiche, cocher « Statut équipe », laisser « Statut super-utilisateur » décoché et ajouter le compte au groupe « Secrétaires ». Se reconnecter avec ce compte pour vérifier que la suppression est réservée au superutilisateur dans cet exercice.

## Données de démonstration

Dans le tableau de bord, ajouter au moins cinq spécialités, cinq médecins, cinq patients et dix rendez-vous fictifs. Utiliser des adresses distinctes et varier les médecins, les dates et les statuts. Joindre un PDF fictif à l’un des rendez-vous pour vérifier le lien vers l’ordonnance dans le front-office.
