# Application front-office — Vues fonctionnelles

Démarrer le serveur avec `uv run python manage.py runserver`. Les données saisies dans le tableau de bord sont utilisées par les vues.

| URL | Résultat |
| --- | --- |
| `/bonjour/3A3/` | Affiche « Bonjour 3A3 ». |
| `/medecins/` | Liste des médecins ordonnée par nom d’utilisateur, avec leurs spécialités. |
| `/medecins/MED001/` | Fiche du médecin, spécialités, rendez-vous et patients. |
| `/rdv/rendez-vous/confirme/` | Liste des rendez-vous confirmés. Les autres valeurs admises sont `en-attente` et `annule`. |
| `/rdv/12345678/` | Tableau « Mes rendez-vous » du patient identifié par son CIN. |
| `/rdv/12345678/1/` | Détails du rendez-vous, accessibles par le lien « Détails ». |

Remplacer les identifiants par ceux des données saisies. Une fiche médecin inexistante, un statut inconnu ou un rendez-vous qui n’appartient pas au patient indiqué renvoie une réponse 404. Le détail affiche un lien vers l’ordonnance jointe ou « Aucune ordonnance ».

Dans cet exercice, le patient est identifié par son CIN dans l’URL. Utiliser des données fictives pour la démonstration.
