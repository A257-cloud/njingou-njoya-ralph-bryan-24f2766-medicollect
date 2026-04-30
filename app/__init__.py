import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    basedir = os.path.abspath(os.path.dirname(__file__))
    db_dir = os.path.join(basedir, '..', 'instance')
    os.makedirs(db_dir, exist_ok=True)

    app.config['SQLALCHEMY_DATABASE_URI'] = (
        'sqlite:///' + os.path.join(db_dir, 'medicollect.db')
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'medicollect-secret-key'

    db.init_app(app)

    with app.app_context():
        from app import models  
        db.create_all()         

    from app.routes import main
    app.register_blueprint(main)

    return app