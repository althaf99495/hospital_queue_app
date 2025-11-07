import pytest
import tempfile
from app import create_app, db
from app.models import User
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def app():
    # create temp database
    db_fd, db_path = tempfile.mkstemp()
    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False

    with app.app_context():
        db.create_all()
        # seed main admin
        admin = User(name="Main Admin", email="admin@test.com", role="main_admin")
        admin.set_password("Admin@123")
        db.session.add(admin)
        db.session.commit()

    yield app

    # teardown
    with app.app_context():
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()
