# TP1 CI/CD - API Flask

## Description

Ce dépôt contient un projet d'exemple pour une chaîne CI/CD avec Jenkins, SonarQube et Docker. L'application est une API Flask simple qui expose des endpoints pour récupérer des utilisateurs et vérifier l'état de santé du service.

La pipeline CI/CD comprend les étapes suivantes :
- récupération du code source
- installation des dépendances
- exécution des tests unitaires
- analyse statique SonarQube
- vérification du Quality Gate SonarQube
- construction d'un conteneur Docker

## Structure du dépôt

- `app.py` : application Flask principale
- `test_app.py` : tests unitaires Pytest
- `Dockerfile` : instructions de construction de l'image Docker
- `docker-compose.yml` : environnement local avec Flask, Jenkins et SonarQube
- `Jenkinsfile` : pipeline Jenkins déclarative
- `sonar-project.properties` : configuration SonarQube
- `pipeline.png` : schéma de la pipeline
- `Rapport_TP1_CICD_BAKOUAN_Ebenezer.pdf` : rapport de projet

## Prérequis

- Python 3.9 ou supérieur
- `pip`
- Docker
- Docker Compose
- Jenkins et SonarQube pour la chaîne CI/CD complète

## Installation locale

1. Créer un environnement virtuel :

```bash
python3 -m venv venv
```

2. Activer l'environnement virtuel :

```bash
source venv/bin/activate
```

3. Installer les dépendances :

```bash
pip install flask pytest
```

4. Lancer l'application :

```bash
python app.py
```

L'API sera disponible sur `http://0.0.0.0:5000`.

## Endpoints

- `GET /users` : retourne la liste des utilisateurs
- `GET /users/<id>` : retourne un utilisateur par identifiant
- `GET /health` : retourne l'état de santé du service

## Exécution des tests

```bash
pytest test_app.py -v
```

## Construction de l'image Docker

```bash
docker build -t tp1-flask-api:latest .
```

### Remarque

Le `Dockerfile` et la configuration SonarQube attendent une structure de projet sous `app/` avec un fichier `app/requirements.txt`. Dans l'état actuel de ce dépôt, l'application est disponible en `app.py` à la racine. Si nécessaire, adaptez ces chemins pour assurer la cohérence entre les fichiers de configuration et l'architecture du projet.

## Pipeline Jenkins

La pipeline déclarative définie dans `Jenkinsfile` exécute les étapes suivantes :

1. Checkout du code source
2. Installation des dépendances Python
3. Exécution des tests unitaires avec Pytest
4. Analyse statique SonarQube
5. Attente et validation du Quality Gate SonarQube
6. Construction de l'image Docker et tagging

### Variables et configuration

- `SONAR_TOKEN` : jeton SonarQube stocké dans les credentials Jenkins
- `DOCKER_IMAGE` : nom de l'image Docker construit par la pipeline
- `DOCKER_TAG` : tag dérivé du numéro de build Jenkins

## Utilisation de Docker Compose

Pour lancer l'application, Jenkins et SonarQube localement :

```bash
docker compose up -d
```

Pour arrêter et supprimer les services :

```bash
docker compose down
```

## Points de vigilance

- Le code contient un bug volontaire dans la méthode `get_user` : la comparaison utilise `is` au lieu de `==`.
- Les tests unitaires sont présents mais un test est volontairement incomplet afin d'illustrer une couverture incomplète.

## Auteur

BAKOUAN Ebenezer
