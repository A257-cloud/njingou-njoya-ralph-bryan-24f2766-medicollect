from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import Patient, DonneesAPI
from app.api_client import MedicalAPIClient
from datetime import datetime

main = Blueprint('main', __name__)

# ─── Page d'accueil ───────────────────────────────────────────────
@main.route('/')
def index():
    total_patients   = Patient.query.count()
    total_api        = DonneesAPI.query.count()
    derniers_patients = Patient.query.order_by(Patient.date_consultation.desc()).limit(5).all()
    return render_template('index.html',
                           total_patients=total_patients,
                           total_api=total_api,
                           derniers_patients=derniers_patients)

# ─── Formulaire d'ajout d'un patient ─────────────────────────────
@main.route('/formulaire', methods=['GET', 'POST'])
def formulaire():
    if request.method == 'POST':
        try:
            patient = Patient(
                nom            = request.form['nom'].strip().upper(),
                prenom         = request.form['prenom'].strip().capitalize(),
                age            = int(request.form['age']),
                sexe           = request.form['sexe'],
                telephone      = request.form['telephone'].strip(),
                email          = request.form.get('email', '').strip(),
                date_naissance = request.form['date_naissance'],
                groupe_sanguin = request.form.get('groupe_sanguin', ''),
                tension        = request.form.get('tension', ''),
                temperature    = float(request.form['temperature']) if request.form.get('temperature') else None,
                poids          = float(request.form['poids'])       if request.form.get('poids')       else None,
                taille         = float(request.form['taille'])      if request.form.get('taille')      else None,
                symptomes      = request.form.get('symptomes', ''),
                diagnostic     = request.form.get('diagnostic', ''),
                medecin        = request.form.get('medecin', '').strip()
            )
            db.session.add(patient)
            db.session.commit()
            flash(f' Patient {patient.prenom} {patient.nom} enregistré avec succès !', 'success')
            return redirect(url_for('main.liste_patients'))
        except ValueError as e:
            flash(f' Erreur de saisie : {str(e)}', 'danger')
        except Exception as e:
            db.session.rollback()
            flash(f' Erreur lors de l\'enregistrement : {str(e)}', 'danger')

    return render_template('formulaire.html')

# ─── Liste de tous les patients ───────────────────────────────────
@main.route('/patients')
def liste_patients():
    recherche = request.args.get('q', '')
    if recherche:
        patients = Patient.query.filter(
            (Patient.nom.ilike(f'%{recherche}%')) |
            (Patient.prenom.ilike(f'%{recherche}%'))
        ).order_by(Patient.date_consultation.desc()).all()
    else:
        patients = Patient.query.order_by(Patient.date_consultation.desc()).all()
    return render_template('patients.html', patients=patients, recherche=recherche)

# ─── Détail d'un patient ──────────────────────────────────────────
@main.route('/patient/<int:id>')
def detail_patient(id):
    patient = Patient.query.get_or_404(id)
    return render_template('detail_patient.html', patient=patient)

# ─── Suppression d'un patient ─────────────────────────────────────
@main.route('/patient/<int:id>/supprimer', methods=['POST'])
def supprimer_patient(id):
    patient = Patient.query.get_or_404(id)
    db.session.delete(patient)
    db.session.commit()
    flash(f' Patient {patient.prenom} {patient.nom} supprimé.', 'info')
    return redirect(url_for('main.liste_patients'))

# ─── Collecte API : stats mondiales ──────────────────────────────
@main.route('/api/collecter-mondial', methods=['POST'])
def collecter_mondial():
    data = MedicalAPIClient.get_stats_mondiales()
    if data['succes']:
        enregistrement = DonneesAPI(
            source       = data['source'],
            pays         = data['pays'],
            cas_total    = data['cas_total'],
            deces_total  = data['deces_total'],
            gueris_total = data['gueris_total'],
            cas_actifs   = data['cas_actifs'],
            population   = data['population']
        )
        db.session.add(enregistrement)
        db.session.commit()
        flash(' Données mondiales collectées et enregistrées !', 'success')
    else:
        flash(f' Erreur API : {data["erreur"]}', 'danger')
    return redirect(url_for('main.dashboard'))

# ─── Collecte API : stats par pays ───────────────────────────────
@main.route('/api/collecter-pays', methods=['POST'])
def collecter_pays():
    pays = request.form.get('pays', 'cameroon')
    data = MedicalAPIClient.get_stats_pays(pays)
    if data['succes']:
        enregistrement = DonneesAPI(
            source       = data['source'],
            pays         = data['pays'],
            cas_total    = data['cas_total'],
            deces_total  = data['deces_total'],
            gueris_total = data['gueris_total'],
            cas_actifs   = data['cas_actifs'],
            population   = data['population']
        )
        db.session.add(enregistrement)
        db.session.commit()
        flash(f' Données de {data["pays"]} collectées !', 'success')
    else:
        flash(f' Erreur API : {data["erreur"]}', 'danger')
    return redirect(url_for('main.dashboard'))

# ─── Dashboard ────────────────────────────────────────────────────
@main.route('/dashboard')
def dashboard():
    patients      = Patient.query.all()
    donnees_api   = DonneesAPI.query.order_by(DonneesAPI.date_collecte.desc()).all()
    liste_pays    = MedicalAPIClient.get_liste_pays()

    # Statistiques patients
    total = len(patients)
    hommes  = sum(1 for p in patients if p.sexe == 'M')
    femmes  = sum(1 for p in patients if p.sexe == 'F')
    age_moy = round(sum(p.age for p in patients) / total, 1) if total > 0 else 0

    groupes = {}
    for p in patients:
        if p.groupe_sanguin:
            groupes[p.groupe_sanguin] = groupes.get(p.groupe_sanguin, 0) + 1

    return render_template('dashboard.html',
                           patients=patients,
                           donnees_api=donnees_api,
                           liste_pays=liste_pays,
                           total=total,
                           hommes=hommes,
                           femmes=femmes,
                           age_moy=age_moy,
                           groupes=groupes)

# ─── API JSON interne (pour AJAX) ────────────────────────────────
@main.route('/api/stats-json')
def stats_json():
    patients = Patient.query.all()
    return jsonify({
        'total_patients': len(patients),
        'hommes':  sum(1 for p in patients if p.sexe == 'M'),
        'femmes':  sum(1 for p in patients if p.sexe == 'F'),
        'age_moyen': round(sum(p.age for p in patients) / len(patients), 1) if patients else 0
    })