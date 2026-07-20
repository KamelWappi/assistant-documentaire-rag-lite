
FROM python:3.10-slim

WORKDIR /app

# On copie d'abord le fichier des dépendances
COPY requirements.txt .

#les bibliothèques Python
RUN pip install --no-cache-dir -r requirements.txt


COPY . .

# port par défaut de Streamlit (8501)
EXPOSE 8501

# Commande de démarrage 
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]