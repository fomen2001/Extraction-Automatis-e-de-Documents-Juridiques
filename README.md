# Extraction-Automatis-e-de-Documents-Juridiques
Projet : Pipeline d'Analyse Intelligente de Documents Juridiques

Pour garantir votre recrutement chez INTESCIA, je vous conseille de réaliser ce projet et de le mettre sur votre GitHub. Il simule exactement le défi de SociétéInfo.

🎯 Objectif

Créer un outil qui prend un PDF de "Statuts de société" ou un "Procès-verbal" (souvent scanné et mal cadré) et en extrait les informations clés (Dénomination, Capital, Dirigeants, Durée) dans un fichier JSON propre.

🛠️ Stack Technique

Python (Pandas, PyMuPDF)

OCR : PaddleOCR (plus performant que Tesseract pour les tableaux) ou EasyOCR.

Analyse de Layout : LayoutParser ou détection de contours avec OpenCV.

Extraction (NLP) :

Option A (Légère) : Spacy avec des règles (EntityRuler).

Option B (Moderne) : Prompt Engineering avec l'API Mistral ou GPT-4o-mini (Zero-shot extraction).

🚀 Étapes de réalisation

1. Prétraitement (Vision)

Convertir les PDF en images haute résolution.

Appliquer un redressement (deskewing) et une binarisation pour améliorer l'OCR.

2. OCR & Segmentation

Extraire le texte avec ses coordonnées (Bounding Boxes).

Identifier les blocs de texte (Titre, Paragraphes, Signatures).

3. Extraction de données structurées

Définir un schéma JSON cible (ex: {"nom_societe": "", "capital_social": 0, "gerant": ""}).

Utiliser un LLM ou un modèle NER pour remplir ce schéma à partir du texte brut extrait.

4. Validation & Interface

Créer un petit script de test qui compare l'extraction avec la vérité terrain (que vous aurez remplie manuellement pour 5-10 documents).

(Optionnel) : Créer une interface Streamlit où l'on dépose le PDF et où le JSON s'affiche à droite.

Pourquoi ce projet vous fera gagner :
INTESCIA cherche quelqu'un qui comprend que l'OCR n'est que la première étape. Le vrai défi est la structuration. En montrant que vous savez gérer le "bruit" des scans et produire un JSON valide, vous prouvez que vous êtes prêt pour le poste.
