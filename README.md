# 📄 Document Scanner - OpenCV + Tkinter

## 📌 Description
Ce projet est une application de scanner de documents développée en Python.  
Il utilise OpenCV pour le traitement d'image et Tkinter pour l'interface graphique.

L’application permet de charger une image, détecter automatiquement un document, corriger sa perspective et générer une version scannée.

---

## 🚀 Fonctionnalités
- Sélection d’image via interface graphique
- Détection automatique du document
- Correction de perspective (redressement)
- Affichage du résultat scanné
- Sauvegarde de l’image finale

---

## 🛠️ Technologies utilisées
- Python
- OpenCV
- NumPy
- Imutils
- Tkinter

---

## ▶️ Instructions d'installation

### 1. Installer les dépendances
```bash
pip install opencv-python numpy imutils
```
### 2. Lancer le scanner

```bash
python scanner.py
```

---

## 📁 Structure du projet

```
document-scanner-opencv/
├── scanner.py       # Script principal
├── document.jpg     # Image de test
└── README.md        # Documentation
```

---

## 🔍 Explication du fonctionnement

1. **Chargement de l'image** — lecture du fichier image
2. **Prétraitement** — conversion en niveaux de gris + détection des bords (Canny)
3. **Détection du contour** — trouver le plus grand contour rectangulaire
4. **Correction de perspective** — transformation homographique (bird's eye view)
5. **Post-traitement** — seuillage adaptatif pour effet scanner

---

## 📸 Résultat
### Avant
<img width="1181" height="1181" alt="document" src="https://github.com/user-attachments/assets/4680469c-2a2e-40c5-ab29-c5dff6721ad4" />

### Après
<img width="703" height="993" alt="Scan final" src="https://github.com/user-attachments/assets/702b6915-d3ec-4228-a51f-2586f48e55b1" />

---

## 👨‍💻 Auteur

**Amine Jeloul**  
🔗 [Dépôt GitHub](https://github.com/aminejeloul100/document-scanner-opencv)

---
