from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from redis import Redis

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'supersecretkey'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    app.redis = Redis(host='localhost', port=6379, db=0)

    # Import blueprints here (AFTER app is created)
    from app.routes import main, auth, queue, admin, patient, doctor
    app.register_blueprint(main.main_bp)
    app.register_blueprint(auth.auth_bp, url_prefix="/auth")
    app.register_blueprint(queue.queue_bp, url_prefix="/queue")
    app.register_blueprint(admin.admin_bp, url_prefix="/admin")
    app.register_blueprint(patient.patient_bp, url_prefix="/patient")
    app.register_blueprint(doctor.doctor_bp, url_prefix="/doctor")

    return app
