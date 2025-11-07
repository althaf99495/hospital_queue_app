import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import redis

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__, instance_relative_config=False)
    app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY", "dev-secret-key")
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DATABASE_URL", "sqlite:///hospital.db")
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = "warning"

    # Configure Redis client on app
    redis_url = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    app.redis = redis.from_url(redis_url, decode_responses=True)

    # Register blueprints (import here to avoid circular imports)
    from app.routes import main, auth, admin, doctor, patient, queue
    app.register_blueprint(main.main_bp)
    app.register_blueprint(auth.auth_bp, url_prefix="/auth")
    app.register_blueprint(admin.admin_bp, url_prefix="/admin")
    app.register_blueprint(doctor.doctor_bp, url_prefix="/doctor")
    app.register_blueprint(patient.patient_bp, url_prefix="/patient")
    app.register_blueprint(queue.queue_bp, url_prefix="/queue")

    # Import models (so flask shell and migrations pick them up)
    from app import models  # noqa: F401

    return app

# user loader moved here to avoid circular import problems
from app.models import User  # noqa: E402
@login_manager.user_loader
def load_user(user_id):
    try:
        return User.query.get(int(user_id))
    except Exception:
        return None
