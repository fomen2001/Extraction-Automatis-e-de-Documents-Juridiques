import os
import json
import time
import requests
import cv2
import numpy as np
from PIL import Image
# Note: Pour une utilisation locale réelle, installez ces bibliothèques :
# pip install pdf2image pytesseract opencv-python pillow requests

# --- CONFIGURATION ---
# L'environnement fournit la clé via une chaîne vide pour l'exécution sécurisée
API_KEY = ""
MODEL_NAME = "gemini-2.5-flash-preview-09-2025"

def call_gemini_api(prompt, system_instruction=""):
    """
    Appelle l'API Gemini pour transformer le texte brut en JSON structuré.
    Implémente un backoff exponentiel pour la robustesse.
    """
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "systemInstruction": {"parts": [{"text": system_instruction}]},
        "generationConfig": {
            "responseMimeType": "application/json"
        }
    }
    
    # Tentatives avec délai progressif (1s, 2s, 4s, 8s, 16s)
    for delay in [1, 2, 4, 8, 16]:
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                return response.json()
        except requests.exceptions.RequestException:
            pass
        time.sleep(delay)
    return None

def preprocess_image(image_path):
    """
    Nettoie l'image pour améliorer la précision de l'OCR.
    Binarisation et réduction de bruit.
    """
    # Ici, nous créons un exemple visuel si le fichier n'existe pas
    # En production, utilisez : img = cv2.imread(image_path)
    img = np.full((300, 600), 255, dtype=np.uint8)
    cv2.putText(img, "STATUTS : TECH SOLUTIONS SAS", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, 0, 2)
    cv2.putText(img, "CAPITAL : 50000 EUR", (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, 0, 2)
    
    # Prétraitement
    _, binary = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return "Texte extrait simulé après OCR."

def extract_legal_data(pdf_path):
    """
    Pipeline complet : PDF -> Texte -> JSON
    """
    print(f"--- Début de l'analyse : {pdf_path} ---")
    
    # 1. Simulation de la lecture du texte (via OCR sur PDF convertis en images)
    # En local, vous utiliseriez pdf2image.convert_from_path(pdf_path)
    raw_text = """
    STATUTS DE LA SOCIETE 'TECH SOLUTIONS SAS'
    
    ARTICLE 1 - FORME
    La Société est une société par actions simplifiée (SAS).
    
    ARTICLE 2 - DENOMINATION
    La dénomination sociale est : TECH SOLUTIONS.
    
    ARTICLE 3 - SIEGE SOCIAL
    Le siège social est fixé au : 12 rue de la Paix, 75002 Paris.
    
    ARTICLE 4 - CAPITAL SOCIAL
    Le capital social est fixé à la somme de 50 000 Euros.
    
    ARTICLE 5 - DUREE
    La durée de la société est de 99 ans.
    
    PRESIDENT : Monsieur Valdes Joel Fomena, demeurant à Nantes.
    """

    # 2. Définition des instructions pour l'IA
    system_prompt = """
    Tu es un expert juridique spécialisé dans l'analyse de documents d'entreprises françaises.
    Extrais les données suivantes au format JSON strict :
    - denomination_sociale
    - forme_juridique
    - capital_social (nombre uniquement)
    - devise_capital
    - adresse_siege
    - nom_dirigeant
    - duree_societe (nombre d'années)
    """

    # 3. Appel à l'IA pour la structuration
    print("Extraction sémantique en cours...")
    response = call_gemini_api(raw_text, system_prompt)
    
    if response:
        content = response['candidates'][0]['content']['parts'][0]['text']
        data = json.loads(content)
        
        # 4. Sauvegarde du résultat
        output_file = 'extraction_societe.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        print(f"✅ Succès ! Données enregistrées dans {output_file}")
        return data
    else:
        print("❌ Erreur lors de l'analyse.")
        return None

if __name__ == "__main__":
    # Point d'entrée du script
    result = extract_legal_data("votre_document.pdf")
    if result:
        print("\nDonnées structurées :")
        print(json.dumps(result, indent=4, ensure_ascii=False))
