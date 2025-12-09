# 1. Image légère Python Alpine
FROM python:3.11-alpine

# 2. Installation des dépendances système
RUN apk update && apk add --no-cache libpq postgresql-dev gcc python3-dev musl-dev

# 3. Dossier de travail
WORKDIR /app

# 4. Installation des dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copie du code
COPY . .

# 6. Création utilisateur et dossiers
RUN addgroup -S appgroup && adduser -S appuser -G appgroup
# CORRECTION ICI : on utilise -p pour ne pas planter si le dossier existe déjà
RUN mkdir -p logs && chown -R appuser:appgroup /app

# 7. Configuration
ENV PORT=5000
EXPOSE $PORT
USER appuser

# 8. Lancement
CMD ["python", "app.py"]
