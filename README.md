# Analyse Prédictive Immobilière - Boston

Ce projet est une application web Flask permettant de prédire le prix médian des maisons à Boston en utilisant un modèle de Machine Learning (**Random Forest**).

## 🚀 Fonctionnalités
- **Design Élégant** : Interface moderne basée sur le glassmorphisme.
- **Prédictions en temps réel** : Saisissez les caractéristiques (CRIM, RM, LSTAT, etc.) et obtenez une estimation instantanée.
- **Architecture Modulaire** : Séparation claire entre la logique du modèle, la configuration et l'interface utilisateur.

## 🛠️ Installation

1. **Cloner le dépôt** :
   ```bash
   git clone <url-du-depot>
   cd Immobilier
   ```

2. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

3. **Lancer l'application** :
   ```bash
   python app.py
   ```
   L'application sera accessible sur `http://127.0.0.1:5000`.

## 📂 Structure du Projet
- `app.py` : Serveur Flask et gestion des routes.
- `modules/model_handler.py` : Chargement et exécution du modèle.
- `static/` : Fichiers CSS.
- `templates/` : Pages HTML (Jinja2).
- `random_forest_model.pkl` : Modèle entraîné.

## 📊 Données
Le modèle utilise le célèbre **Boston Housing Dataset**.

---
Développé avec passion par [Votre Nom/Pseudo]
