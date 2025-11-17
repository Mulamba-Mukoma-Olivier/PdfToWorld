# ✅ 1. Image de base avec Python
FROM python:3.11-slim

# ✅ 2. Installer dépendances système nécessaires à PyQt6 et pdf2docx
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    x11-apps \
    && rm -rf /var/lib/apt/lists/*

# ✅ 3. Créer dossier de travail dans le conteneur
WORKDIR /app

# ✅ 4. Copier ton code source (y compris images/icon.ico)
COPY . /app

# ✅ 5. Installer les dépendances Python (PyQt6, pdf2docx)
RUN pip install --upgrade pip && \
    pip install PyQt6 pdf2docx

# ✅ 6. Commande de lancement
CMD ["python", "app.py"]
