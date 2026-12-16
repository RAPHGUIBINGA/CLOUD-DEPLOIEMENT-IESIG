# University API – Gestion des étudiants

## Présentation

Ce projet universitaire consiste à développer une API de gestion des étudiants avec FastAPI et Django, puis à exploiter les données avec Python et Pandas.

## Technologies utilisées

- Python 3.13
- FastAPI : création de l'API REST
- Django : modèle et stockage des étudiants
- SQLite : base de données
- Pandas : analyse et traitement des données
- JupyterLab : exécution du notebook
- Postman : tests des requêtes HTTP

## Fonctionnalités de l'API

| Méthode | Endpoint | Fonction |
|---|---|---|
| GET | / | Accueil |
| GET | /students | Liste des étudiants |
| POST | /students | Ajouter un étudiant |
| GET | /students/{student_id} | Consulter un étudiant |
| PUT | /students/{student_id} | Remplacer un étudiant |
| PATCH | /students/{student_id} | Modifier certains champs |
| DELETE | /students/{student_id} | Supprimer un étudiant |

## Installation

Créer et activer un environnement virtuel :

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

Appliquer les migrations :

```powershell
& ".\.venv\Scripts\python.exe" manage.py migrate
```

## Lancement de l'API

Depuis la racine du projet :

```powershell
& ".\.venv\Scripts\python.exe" -m uvicorn backend.main:app --reload
```

L'API est accessible à l'adresse :

http://127.0.0.1:8000

Documentation interactive Swagger :

http://127.0.0.1:8000/docs

## Analyse des données

Le notebook `analyse_etudiants.ipynb` utilise l'API HTTP pour récupérer et manipuler les données avec Pandas.

Les fichiers produits sont :

- `etudiants.csv` : export des étudiants de sexe masculin avec dates formatées.
- `etudiants.xlsx` : classeur contenant les feuilles Etudiants, Effectifs et Naissances.

Pour ouvrir le notebook :

```powershell
& ".\.venv\Scripts\python.exe" -m jupyter lab
```

## Tests

La collection Postman exportée est disponible dans :

`universityapi.postman_collection.json`

Elle contient les requêtes de test de l'API.

## Structure du projet

```text
CLOUD-DEPLOIEMENT-IESIG/
├── backend/
│   ├── __init__.py
│   └── main.py
├── students/
│   ├── migrations/
│   └── models.py
├── university/
│   └── settings.py
├── analyse_etudiants.ipynb
├── etudiants.csv
├── etudiants.xlsx
├── universityapi.postman_collection.json
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```
