# University API – Gestion des étudiants

API REST de gestion des étudiants réalisée dans le cadre d'un projet universitaire. Le projet associe **FastAPI**, **Django** et **SQLite** pour la gestion des données, ainsi que **Python** et **Pandas** pour leur analyse et leur exploitation.

**Statut :** projet universitaire – démonstration locale.

## 1. Objectifs du projet

- Concevoir une API REST permettant de gérer des étudiants.
- Utiliser Django ORM pour la gestion et la persistance des données.
- Exposer les fonctionnalités avec FastAPI.
- Valider les données à l'aide de Pydantic.
- Gérer les réponses et les erreurs HTTP.
- Tester les endpoints avec Postman et Swagger.
- Exploiter les données avec Pandas et produire des exports CSV et Excel.

## 2. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3.13 | Langage principal |
| FastAPI | Développement de l'API REST |
| Django | Modèles de données et ORM |
| SQLite | Base de données locale |
| Pydantic | Validation des données |
| Pandas | Analyse et traitement des données |
| JupyterLab | Environnement d'analyse |
| Postman | Tests des requêtes HTTP |
| Swagger / OpenAPI | Documentation interactive |
| Git / GitHub | Gestion de versions et hébergement du code |

## 3. Fonctionnalités de l'API

L'API propose les opérations CRUD (Create, Read, Update, Delete).

| Méthode | Endpoint | Fonction |
|---|---|---|
| GET | `/` | Accueil de l'API |
| GET | `/students` | Liste des étudiants |
| POST | `/students` | Création d'un étudiant |
| GET | `/students/{student_id}` | Consultation d'un étudiant |
| PUT | `/students/{student_id}` | Remplacement des informations |
| PATCH | `/students/{student_id}` | Modification partielle |
| DELETE | `/students/{student_id}` | Suppression d'un étudiant |

La validation des données et la gestion des erreurs permettent notamment de traiter les situations suivantes :

- Données invalides : HTTP 422.
- Étudiant inexistant : HTTP 404.
- Modification partielle sans changement : HTTP 400.
- Suppression réussie : HTTP 204.

## 4. Architecture du projet

Le projet repose sur une séparation entre la configuration Django, la gestion des données et l'exposition de l'API.

- `backend/` : initialisation et définition de l'API FastAPI.
- `students/` : application Django et modèle étudiant.
- `university/` : configuration du projet Django.
- `analyse_etudiants.ipynb` : notebook d'analyse des données.
- `captures/` : captures des tests réalisés avec Postman et Swagger.

## 5. Installation et configuration

### Prérequis

- Windows avec PowerShell.
- Python 3.13.
- Git.

### Cloner le dépôt

```powershell
git clone https://github.com/RAPHGUIBINGA/CLOUD-DEPLOIEMENT-IESIG.git
cd CLOUD-DEPLOIEMENT-IESIG
```

### Créer l'environnement virtuel

Si Python 3.13 est installé dans le dossier utilisateur Windows :

```powershell
$python = "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe"
& $python -m venv .venv
```

### Installer les dépendances

```powershell
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

### Configurer la clé secrète Django

Le projet utilise la variable d'environnement `DJANGO_SECRET_KEY`.

Pour générer une clé locale :

```powershell
$env:DJANGO_SECRET_KEY = (& ".\.venv\Scripts\python.exe" -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
```

Cette variable doit être définie dans chaque nouvelle session PowerShell avant le lancement de l'application.

Le fichier `.env.example` fournit un exemple de configuration. Il ne charge pas automatiquement les variables d'environnement.

**Important :** ne jamais publier une véritable clé secrète dans le dépôt GitHub.

### Appliquer les migrations

```powershell
& ".\.venv\Scripts\python.exe" manage.py migrate
```

Cette commande initialise la base de données SQLite locale.

## 6. Lancement de l'API

Depuis le dossier racine du projet :

```powershell
& ".\.venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

L'API est accessible à l'adresse :

`http://127.0.0.1:8000`

Documentation interactive Swagger :

`http://127.0.0.1:8000/docs`

Pour arrêter le serveur, utiliser `Ctrl + C` dans le terminal.

## 7. Tests et validation

Les tests fonctionnels ont été réalisés avec Postman et Swagger.

Les scénarios vérifiés comprennent :

- Consultation de la liste des étudiants.
- Création d'un étudiant.
- Consultation d'un étudiant par son identifiant.
- Modification complète avec PUT.
- Modification partielle avec PATCH.
- Suppression d'un étudiant.
- Rejet de données invalides.
- Gestion des étudiants inexistants.
- Vérification des codes de réponse HTTP.

La collection Postman est disponible à la racine du projet :

`universityapi.postman_collection.json`

Les captures des tests sont regroupées dans :

- `captures/Postman/`
- `captures/Swagger/`

## 8. Analyse et exploitation des données

Le notebook `analyse_etudiants.ipynb` utilise l'API HTTP pour récupérer les données des étudiants, puis les exploite avec Pandas.

Les livrables générés sont :

| Fichier | Contenu |
|---|---|
| `etudiants.csv` | Export filtré des étudiants masculins avec dates formatées |
| `etudiants.xlsx` | Classeur Excel avec les feuilles Etudiants, Effectifs et Naissances |

Pour lancer JupyterLab :

```powershell
& ".\.venv\Scripts\python.exe" -m jupyter lab
```

## 9. Limites du projet

Ce projet constitue une démonstration universitaire exécutée en environnement local.

Il ne revendique pas de déploiement public en production, de supervision automatisée ou de mécanisme de haute disponibilité.

La base SQLite est créée localement lors de l'application des migrations. Elle n'est pas versionnée dans Git.

## 10. Auteur et dépôt GitHub

Projet réalisé dans le cadre d'une formation en informatique, avec une orientation développement d'API et exploitation de données.

**Dépôt GitHub :**

https://github.com/RAPHGUIBINGA/CLOUD-DEPLOIEMENT-IESIG