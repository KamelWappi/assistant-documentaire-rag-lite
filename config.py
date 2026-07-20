import os

# Si on est dans Docker, on pointe vers host.docker.internal, sinon localhost
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# Modèles Ollama
# LLM pour la génération de texte
LLM_MODEL = "llama3"

# Modèle pour transformer le texte en vecteurs (embeddings)
EMBEDDING_MODEL = "nomic-embed-text"

# Paramètres de découpage du document (chunk)
# Taille de chaque morceau de texte en caracteres)
CHUNK_SIZE = 1000

# Chevauchement entre deux morceaux pour ne pas couper une phrase au milieu du sens
CHUNK_OVERLAP = 200

# Dossier de stockage local pour ChromaDB
CHROMA_PATH = "./chroma_db"

# docker run -d -p 8501:8501 --add-host=host.docker.internal:host-gateway -e OLLAMA_HOST="http://host.docker.internal:11434" rag-app

# https://gz7sn0c0-8501.uks1.devtunnels.ms/