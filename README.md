# 🎭 Projet 7 : Système de Reconnaissance Faciale et Émotions

## 💡 L'Idée du Projet
Ce projet s'inscrit dans le domaine de l'**Affective Computing** (informatique affective). L'objectif est de créer une interface capable d'interpréter le langage non-verbal humain à travers l'analyse des micro-expressions faciales. 

En transformant un flux vidéo brut en données analytiques, ce système permet de quantifier des états émotionnels. C'est un outil puissant pour l'analyse de l'expérience utilisateur (UX), le support à l'accessibilité ou encore l'étude du comportement en temps réel.

---

## 🎯 Objectifs du Projet
Le **Projet 7** répond aux besoins suivants :
* **Détection de visages :** Identification et localisation en temps réel.
* **Classification des émotions :** Analyse de 7 états (Joie, Tristesse, Colère, Peur, Dégoût, Surprise, Neutre).
* **Analyse démographique :** Structure prête pour l'intégration de l'âge et du genre.
* **Interface Interactive :** Déploiement d'un tableau de bord web fluide.
* **Localisation :** Traduction complète des résultats en français.

---

## 🛠️ Stack Technique
* **Langage :** Python 3.8+
* **Interface Web :** [Streamlit](https://streamlit.io/)
* **Moteur d'IA :** [DeepFace](https://github.com/serengil/deepface) (Réseaux de neurones convolutionnels - CNN)
* **Vision par Ordinateur :** [OpenCV](https://opencv.org/)

---

## ⚙️ Installation et Lancement

### 1. Installation des dépendances
Ouvrez votre terminal et installez les bibliothèques nécessaires :
```bash
pip install streamlit opencv-python deepface tf-keras