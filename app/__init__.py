from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from redis import Redis

db = SQLAlchemy()
# login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'supersecretkey'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    # login_manager.init_app(app)

    # Initialize Redis
    app.redis = Redis(host='localhost', port=6379, db=0)

    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.queue import queue_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(queue_bp, url_prefix="/queue")

    return app
