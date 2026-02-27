import cv2
import numpy as np
import os
import json
from django.conf import settings
from .models import Terroriste

# Chemins
MODEL_PATH = os.path.join(settings.MEDIA_ROOT, 'lbph_model.yml')
MAP_PATH = os.path.join(settings.MEDIA_ROOT, 'label_map.json')
CASCADE_PATH = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'

# Détecteur de visages
face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
FACE_SIZE = (200, 200)  # taille fixe pour LBPH

def detect_face(image_path):
    """Détecte un visage dans l'image et retourne le visage redimensionné (ou None)"""
    img = cv2.imread(image_path)
    if img is None:
        return None
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    if len(faces) == 1:
        (x, y, w, h) = faces[0]
        face_roi = gray[y:y+h, x:x+w]
        face_roi = cv2.resize(face_roi, FACE_SIZE)
        return face_roi
    return None  # zéro ou plusieurs visages → on ignore

def train_model():
    """Entraîne le modèle LBPH avec tous les terroristes et sauvegarde"""
    terroristes = Terroriste.objects.all()
    faces = []
    labels = []
    label_map = {}

    for idx, t in enumerate(terroristes):
        photo_path = os.path.join(settings.MEDIA_ROOT, t.photo.name)
        if not os.path.exists(photo_path):
            continue
        face = detect_face(photo_path)
        if face is not None:
            faces.append(face)
            labels.append(idx)
            label_map[idx] = t.id

    if len(faces) == 0:
        # Pas de visages → on supprime les anciens fichiers
        if os.path.exists(MODEL_PATH):
            os.remove(MODEL_PATH)
        if os.path.exists(MAP_PATH):
            os.remove(MAP_PATH)
        return

    # Création et entraînement
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))
    recognizer.save(MODEL_PATH)

    # Sauvegarde de la correspondance label -> id
    with open(MAP_PATH, 'w') as f:
        json.dump(label_map, f)

def predict_face(image_path, confidence_threshold=100):
    """Prédit l'identité à partir d'une image"""
    if not os.path.exists(MODEL_PATH) or not os.path.exists(MAP_PATH):
        return None

    face = detect_face(image_path)
    if face is None:
        return None

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(MODEL_PATH)

    label, confidence = recognizer.predict(face)

    with open(MAP_PATH, 'r') as f:
        label_map = json.load(f)
    # Conversion des clés en int
    label_map = {int(k): v for k, v in label_map.items()}

    if label in label_map and confidence < confidence_threshold:
        terroriste_id = label_map[label]
        try:
            t = Terroriste.objects.get(id=terroriste_id)
            return {
                'id': t.id,
                'nom': t.nom,
                'alias': t.alias,
                'nationalite': t.nationalite,
                'description': t.description,
                'niveau_menace': t.niveau_menace,
                'statut': t.statut,
                'confidence': confidence
            }
        except Terroriste.DoesNotExist:
            return None
    return None