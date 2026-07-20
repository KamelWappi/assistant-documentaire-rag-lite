import pypdf
import chromadb
import ollama
import config

def lecture(fichier):
    # Extraction du texte  du PDF avec pypdf
    reader = pypdf.PdfReader(fichier)
    texte_pdf = ""
    for page in reader.pages:
        texte_pdf += page.extract_text() or ""

    # 2. Découper le texte en chunks (tranches de 1000 caractères)
    taille_chunk = config.CHUNK_SIZE
    decoupe = config.CHUNK_OVERLAP
    chunks = []
    
    debut = 0 # on part du 1er caractere
    while debut < len(texte_pdf):
        fin = debut + taille_chunk # on prends 1000 caractres
        chunk = texte_pdf[debut:fin] 
        chunks.append(chunk) # on ajoute à la liste de morceaux
        debut += taille_chunk - decoupe

    # Stockage dans ChromaDB avec les embeddings Ollama
    client = chromadb.PersistentClient(path=config.CHROMA_PATH)
    
    # On supprime la collection pour réinitialiser
    try:
        client.delete_collection("pdf_rag")
    except:
        pass
    collection = client.create_collection("pdf_rag")

    # Pour chaque chunk, on calcule son embedding via Ollama et on le mets dans Chroma
    for index, chunk in enumerate(chunks):
        response = ollama.embeddings(model=config.EMBEDDING_MODEL, prompt=chunk)
        vector = response["embedding"]
        
        collection.add(
            documents=[chunk],
            embeddings=[vector],
            ids=[f"{index}"]
        )

    return len(chunks)


def questions(question):
    # 1. Calculer levector de la question posée
    query_vector = ollama.embeddings(model=config.EMBEDDING_MODEL, prompt=question)["embedding"]

    #  on cherche dans ChromaDB les 3 chunks les plus proches
    client = chromadb.PersistentClient(path=config.CHROMA_PATH)
    collection = client.get_collection("pdf_rag")
    
    resultats = collection.query(
        query_embeddings=[query_vector],
        n_results=3
    )
    
    relevant_chunks = resultats["documents"][0]
    context = "\n\n".join(relevant_chunks)

    #  le prompt pour interooger llama3
    prompt = f"""Tu es un assistant IA précis. Réponds à la question en t'appuyant uniquement sur le contexte fourni ci-dessous.
Si la réponse ne se trouve pas dans le contexte, dis poliment que l'information n'est pas présente dans le document.

Contexte :
{context}

Question :
{question}

Réponse :"""

    # Génerer la réponse avec Llama 3 
    response = ollama.generate(model=config.LLM_MODEL, prompt=prompt)
    
    return response["response"], relevant_chunks