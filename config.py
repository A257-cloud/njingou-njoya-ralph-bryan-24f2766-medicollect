import os

class Config:
    # Clé secrète pour sécuriser les sessions Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'medicollect-secret-2024'
    
    # Chemin vers la base de données SQLite
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database/medicollect.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # URL de l'API médicale publique (Open Disease Data)
    API_BASE_URL = 'https://disease.sh/v3/covid-19'