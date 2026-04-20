# ============================================================
# Dockerfile - TP1 CI/CD - Institut 2iE
# Auteur : BAKOUAN Ebenezer
# ============================================================

# Image de base officielle Python 3.9 (variante allégée)
FROM python:3.9-slim

# Metadonnees de l'image
LABEL maintainer="BAKOUAN Ebenezer <bakouan@2ie-edu.org>"
LABEL description="API Flask - TP1 Chaine CI/CD"
LABEL version="1.0"

# Definir le repertoire de travail dans le conteneur
WORKDIR /app

# Copier en premier le fichier des dependances pour profiter
# du mecanisme de cache des couches Docker :
# si requirements.txt n'a pas change, cette couche est reutilisee.
COPY app/requirements.txt .

# Installer les dependances Python
# --no-cache-dir : evite de conserver le cache pip dans l'image (image plus legere)
RUN pip install --no-cache-dir -r requirements.txt

# Copier le reste du code source de l'application
COPY app/ .

# Exposer le port sur lequel Flask ecoute
EXPOSE 5000

# Variable d'environnement : desactiver le mode debug en production
ENV FLASK_ENV=production

# Commande de demarrage du conteneur
# On utilise python directement (pas flask run) pour eviter le rechargement auto
CMD ["python", "app.py"]
