import streamlit as st
import pipeline  # On importe notre fichier pipeline.py qu'on vient de créer 
import time

# Configuration de la page
st.set_page_config(page_title=" Assistant documentaire Lite RAG", page_icon="📄")
st.title("💼 Discutez avec votre PDF")

# ---------------------------------------------------------
# BARRE LATÉRALE : Importation et traitement du PDF

with st.sidebar:
    st.header(" Charger le document")
    
    # Composant Streamlit pour uploader un fichier PDF
    fichier = st.file_uploader("Choisissez un fichier PDF", type=["pdf"])
    
    # Bouton pour déclencher le traitement du PDF
    if fichier is not None and st.button("Traiter le document"):
        with st.spinner("Lecture, création des vecteurs et stockage dans ChromaDB..."):

                # départ du chrono
                start_time = time.time()

                # On appelle la fonction qu'on a écrite dans pipeline.py
                nb_chunks = pipeline.lecture(fichier)

                # Fin du chrono
                execution_time = time.time() - start_time

            
           
                st.success(f"Document traité avec succès ! {nb_chunks} morceaux stockés.")
                st.caption(f"Temps d'indexation : {execution_time} secondes")
# ---------------------------------------------------------
# ZONE PRINCIPALE : Question / Réponse

st.header(" Posez votre question")

# Champ de saisie pour la question
question = st.text_input("Que voulez-vous savoir sur ce document ?")

# Bouton pour lancer la recherche
if question:
    if st.button("Obtenir la réponse"):
        with st.spinner("Recherche dans ChromaDB et génération par Llama 3..."):
            try:
                # départ du chrono
                start_time = time.time()

                # On appelle notre deuxième fonction de pipeline.py
                reponse, sources = pipeline.questions(question)
            
                # Fin du chrono
                execution_time = time.time() - start_time
                
                st.caption(f"Réponse genérée en {execution_time} secondes")
    
                
                # Affichage de la réponse de Llama 3
                st.markdown("###  Réponse :")
                st.write(reponse)
                
                # Affichage des 3 extraits utilisés 
                with st.expander("Voir les 3 extraits du PDF utilisés par le RAG"):
                    for index, extrait in enumerate(sources):
                        st.markdown(f"**Extrait {index + 1} :**")
                        st.info(extrait)
                        
            except Exception as e:
                st.error("Erreur : Assurez-vous d'avoir bien traité un PDF avant de poser une question !")