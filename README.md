📑 Pipeline d'Analyse Intelligente de Documents Juridiques

Ce projet simule le défi technologique de SociétéInfo (Groupe INTESCIA) : transformer des documents juridiques hétérogènes et souvent scannés (PDF) en données structurées et exploitables.

🎯 Objectifs

Digitalisation : Convertir des documents complexes (statuts, PV d'AG) en JSON.

Robustesse : Gérer les défauts de scan via le prétraitement d'image.

Sémantique : Utiliser l'IA (LLM) pour extraire le sens plutôt que de simples mots-clés.

🛠️ Stack Technique

Interface : Streamlit (Python).

Vision (Pre-processing) : OpenCV (Redressement, Binarisation).

Extraction (NLP) : Modèle Gemini 2.5 (Prompt Engineering pour sortie JSON stricte).

Manipulation Data : Pandas, JSON, NumPy.

🚀 Architecture du Pipeline

Vision par ordinateur :

Deskewing : Calcul de l'angle d'inclinaison pour redresser le texte.

Binarisation : Seuil adaptatif pour éliminer les bruits de fond et ombres du scan.

OCR (Simulation) :

Extraction des blocs de texte.

Extraction Sémantique :

Envoi du texte brut à un LLM avec une instruction système stricte pour garantir un format JSON valide.

Validation :

Interface de prévisualisation permettant de comparer visuellement le document et la donnée extraite.

📦 Installation (Local)

Installez les dépendances :

pip install streamlit opencv-python numpy pillow requests


Lancez l'application :

streamlit run legal_doc_pipeline.py


Projet réalisé par Valdes Joel FOMENA TSATSOP dans le cadre de sa candidature pour le Groupe INTESCIA.