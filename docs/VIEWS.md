# Application front-office — Vues et formulaires

Démarrer le serveur avec `uv run python manage.py runserver`. Les données saisies dans le tableau de bord sont utilisées par les vues.

| URL | Résultat |
| --- | --- |
| `/bonjour/3A3/` | Affiche « Bonjour 3A3 ». |
| `/medecins/` | Liste des médecins ordonnée par nom d’utilisateur, avec leurs spécialités. |
| `/medecins/MED001/` | Fiche du médecin, spécialités, rendez-vous et patients. |
| `/rdv/rendez-vous/confirme/` | Liste des rendez-vous confirmés. Les autres valeurs admises sont `en-attente` et `annule`. |
| `/patients/` | Choisir un patient et ouvrir « Mes rendez-vous ». |
| `/rdv/` | Tous les rendez-vous. |
| `/rdv/detail/1/` | Fiche du rendez-vous. |
| `/rdv/2/nouveau/` | Choisir le médecin, la date et le motif. Le statut initial est « En attente ». |
| `/rdv/2/1/modifier/` | Modifier la date et le motif tant que le rendez-vous est en attente. |
| `/rdv/2/1/annuler/` | Annuler par POST depuis le tableau du patient. |
| `/rdv/2/1/supprimer/` | Confirmer la suppression puis revenir à la liste des patients. |
| `/rdv/2/` | Tableau « Mes rendez-vous » du patient identifié par son identifiant utilisateur. |
| `/rdv/2/1/` | Détails du rendez-vous, accessibles par le lien « Détails ». |

Remplacer les identifiants par ceux des données saisies. Une fiche médecin inexistante, un statut inconnu ou un rendez-vous qui n’appartient pas au patient indiqué renvoie une réponse 404. Le détail affiche un lien vers l’ordonnance jointe ou « Aucune ordonnance ».

Dans cet exercice, le patient est identifié par son identifiant utilisateur dans l’URL. Utiliser des données fictives pour la démonstration.
