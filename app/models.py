from datetime import datetime
from app import db

class Patient(db.Model):
    __tablename__ = 'patients'

    id            = db.Column(db.Integer, primary_key=True)
    nom           = db.Column(db.String(100), nullable=False)
    prenom        = db.Column(db.String(100), nullable=False)
    age           = db.Column(db.Integer,     nullable=False)
    sexe          = db.Column(db.String(10),  nullable=False)
    telephone     = db.Column(db.String(20),  nullable=False)
    email         = db.Column(db.String(120), nullable=True)
    date_naissance= db.Column(db.String(20),  nullable=False)

    # Données médicales
    groupe_sanguin= db.Column(db.String(5),   nullable=True)
    tension       = db.Column(db.String(20),  nullable=True)
    temperature   = db.Column(db.Float,       nullable=True)
    poids         = db.Column(db.Float,       nullable=True)
    taille        = db.Column(db.Float,       nullable=True)
    symptomes     = db.Column(db.Text,        nullable=True)
    diagnostic    = db.Column(db.Text,        nullable=True)

    date_consultation = db.Column(db.DateTime, default=datetime.utcnow)
    medecin           = db.Column(db.String(100), nullable=True)

    def imc(self):
        if self.poids and self.taille and self.taille > 0:
            return round(self.poids / ((self.taille / 100) ** 2), 2)
        return None

    def __repr__(self):
        return f'<Patient {self.prenom} {self.nom}>'


class DonneesAPI(db.Model):
    __tablename__ = 'donnees_api'

    id           = db.Column(db.Integer, primary_key=True)
    source       = db.Column(db.String(100), nullable=False)
    pays         = db.Column(db.String(100), nullable=True)
    cas_total    = db.Column(db.Integer,     nullable=True)
    deces_total  = db.Column(db.Integer,     nullable=True)
    gueris_total = db.Column(db.Integer,     nullable=True)
    cas_actifs   = db.Column(db.Integer,     nullable=True)
    population   = db.Column(db.BigInteger,  nullable=True)
    date_collecte= db.Column(db.DateTime,    default=datetime.utcnow)

    def taux_mortalite(self):
        if self.cas_total and self.cas_total > 0:
            return round((self.deces_total / self.cas_total) * 100, 2)
        return 0

    def __repr__(self):
        return f'<DonneesAPI {self.pays} - {self.date_collecte}>'