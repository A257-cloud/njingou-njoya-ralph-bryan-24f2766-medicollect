Application web de gestion médicale développée avec Flask. Elle permet d'enregistrer des dossiers patients, consulter leurs données médicales, 
et collecter des statistiques épidémiologiques mondiales via une API externe.
# Fonctionnalités 
1- Gestion des patients — Ajout, consultation, recherche et suppression de dossiers
2- Données médicales — Tension, température, poids, taille, groupe sanguin, symptômes, diagnostic
3- Dashboard analytique — Statistiques par sexe, âge moyen, répartition des groupes sanguins
4- Collecte API — Données épidémiologiques mondiales et par pays en temps réel
5- Calcul IMC — Calcul automatique de l'indice de masse corporelle

# Technologies Utilisés
- Python3.x Langage principal
- Html/css language frontend
- Flask3.x  Framework web

# Installation locale
Prérequis

Python 3.8+
pip
Git

#1. Cloner le dépôt
bashgit clone https://github.com/A257-cloud/mediCollect.git
cd mediCollect
#2. Créer et activer l'environnement virtuel
bash# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
#3. Installer les dépendances
bashpip install -r requirements.txt
#4. Lancer l'application
bashpython run.py
 L'application sera disponible sur : http://127.0.0.1:5000 

 
