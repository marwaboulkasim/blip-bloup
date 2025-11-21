# Utilise une image Python officielle
FROM python:3.12-slim

# Variables d'environnement pour Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Crée le répertoire app
WORKDIR /app

# Copie les fichiers
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Port exposé
EXPOSE 8000

# Commande pour lancer Flask via Gunicorn
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:8000"]
