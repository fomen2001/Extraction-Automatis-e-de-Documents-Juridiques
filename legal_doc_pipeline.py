import streamlit as st
import os
import json
import time
import requests
import cv2
import numpy as np
from PIL import Image
import io
import base64

# Note: Pour une utilisation locale, installez :
# pip install streamlit pdf2image pytesseract opencv-python pillow requests

# --- CONFIGURATION ---
API_KEY = ""  # Fournie par l'environnement
MODEL_NAME = "gemini-2.5-flash-preview-09-2025"

# --- LOGIQUE DE TRAITEMENT (BACKEND) ---

def call_gemini_api(prompt, system_instruction=""):
    """Appelle l'API Gemini avec backoff exponentiel."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "systemInstruction": {"parts": [{"text": system_instruction}]},
        "generationConfig": {"responseMimeType": "application/json"}
    }
    for delay in [1, 2, 4, 8, 16]:
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                return response.json()
        except:
            pass
        time.sleep(delay)
    return None

def deskew_image(image):
    """Redressement de l'image (Simulation OpenCV)."""
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    coords = np.column_stack(np.where(gray < 127))
    angle = cv2.minAreaRect(coords)[-1]
    if angle < -45: angle = -(90 + angle)
    else: angle = -angle
    (h, w) = gray.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(gray, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return rotated

def preprocess_for_ocr(rotated_gray):
    """Binarisation adaptative pour maximiser la qualité OCR."""
    binary = cv2.adaptiveThreshold(rotated_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    return binary

# --- INTERFACE UTILISATEUR (STREAMLIT) ---

def main():
    st.set_page_config(page_title="SociétéInfo - Legal Doc Extractor", layout="wide")
    
    st.title("📑 Pipeline d'Analyse de Documents Juridiques")
    st.markdown("Extraction structurée de données (Statuts, Procès-verbaux) par IA & OCR.")

    with st.sidebar:
        st.header("Paramètres")
        st.info("Ce pipeline simule l'OCR et utilise Gemini 2.5 pour l'extraction sémantique JSON.")
        if st.button("Réinitialiser"):
            st.rerun()

    uploaded_file = st.file_uploader("Déposez votre document (PDF ou Image)", type=["pdf", "png", "jpg", "jpeg"])

    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader("Prévisualisation & Traitement")
            # Simulation : On traite le fichier comme une image pour la démo
            file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
            img = cv2.imdecode(file_bytes, 1)
            
            if img is not None:
                st.image(img, caption="Document Original", use_container_width=True)
                
                with st.expander("Étapes de Vision (Computer Vision)"):
                    processed_gray = deskew_image(img)
                    st.image(processed_gray, caption="1. Redressement (Deskewing)", use_container_width=True)
                    binary_img = preprocess_for_ocr(processed_gray)
                    st.image(binary_img, caption="2. Binarisation (Thresholding)", use_container_width=True)
            else:
                st.warning("Aperçu non disponible (Format PDF simulé).")

        with col2:
            st.subheader("Extraction JSON")
            if st.button("Lancer l'extraction intelligente"):
                with st.spinner("Analyse sémantique en cours..."):
                    # Texte simulé (ce qui sortirait de l'OCR)
                    raw_ocr_text = """
                    STATUTS DE LA SOCIETE 'EXEMPLE TECH SAS'
                    OBJET SOCIAL : Développement de logiciels.
                    DENOMINATION : EXEMPLE TECH.
                    SIEGE SOCIAL : 45 avenue des Champs-Élysées, 75008 Paris.
                    CAPITAL SOCIAL : Le capital est fixé à 25 000 Euros divisé en 1000 actions.
                    DUREE : 99 années à compter de l'immatriculation.
                    PRESIDENT : M. Jean Dupont, né le 12/05/1985 à Lyon.
                    """

                    system_prompt = """
                    Tu es un expert juridique. Extrais les données au format JSON :
                    - denomination_sociale
                    - forme_juridique
                    - capital_social (nombre)
                    - devise
                    - siege_social
                    - nom_dirigeant
                    - duree_societe (nombre d'années)
                    """

                    response = call_gemini_api(raw_ocr_text, system_prompt)
                    
                    if response:
                        try:
                            json_data = json.loads(response['candidates'][0]['content']['parts'][0]['text'])
                            st.json(json_data)
                            
                            # Téléchargement
                            json_str = json.dumps(json_data, indent=4, ensure_ascii=False)
                            st.download_button(
                                label="Télécharger le JSON",
                                data=json_str,
                                file_name="extraction_societe.json",
                                mime="application/json"
                            )
                        except:
                            st.error("Erreur de parsing du JSON.")
                    else:
                        st.error("L'IA n'a pas pu répondre. Vérifiez votre connexion.")

    else:
        st.info("Veuillez uploader un document pour commencer.")

if __name__ == "__main__":
    main()