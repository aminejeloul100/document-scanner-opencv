# 📄 Rapport de Projet – Document Scanner avec OpenCV

## 👤 Nom
Mohamed Amine JELOUL  
Filière : Big Data et Intelligence Artificielle  
Année : 4ème année – Informatique Programme ESIN  
Établissement : Université Internationale de Rabat  

---

## 1. Introduction
Ce projet consiste à développer une application de scanner de documents en Python.  
À partir d’une photo contenant un document, le programme détecte automatiquement le document, le redresse et produit une image finale similaire à un scan classique.

L’objectif est d’appliquer les concepts de vision par ordinateur : traitement d’image, détection de contours et transformation de perspective.

---

## 2. Objectifs du projet
- Charger une image
- Détecter automatiquement le document
- Identifier les 4 coins du document
- Redresser l’image
- Sauvegarder le résultat final

---

## 3. Technologies utilisées
- Python 3
- OpenCV
- NumPy
- Imutils
- Tkinter

---

## 4. Principe général
Pipeline du projet :
1. Lecture de l’image
2. Conversion en niveaux de gris
3. Flou gaussien
4. Détection des contours
5. Sélection du document
6. Approximation des 4 coins
7. Transformation de perspective

---

## 5. Explication du fonctionnement
Le programme suit ces étapes :

- Chargement de l’image
- Prétraitement (gris + flou)
- Détection des bords avec Canny
- Recherche des contours
- Sélection du plus grand contour
- Transformation de perspective pour redresser l’image

---

## 6. Interface graphique
L’application utilise Tkinter pour :
- Choisir une image
- Lancer le scan
- Prévisualiser le résultat
- Sauvegarder l’image finale

---

## 7. Résultat
Le système permet d’obtenir une image redressée et propre comme un document scanné réel.

---

## 8. Conclusion
Ce projet a permis d’appliquer les techniques de vision par ordinateur pour résoudre un problème réel : le scan automatique de documents.

Il montre l’efficacité d’OpenCV pour le traitement d’image.
