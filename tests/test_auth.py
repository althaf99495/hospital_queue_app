import os
import sys

# Add project root (the folder containing 'app/') to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import pytest
from app import create_app, db
from app.models import User


@pytest.fixture
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "WTF_CSRF_ENABLED": False,   # disable CSRF for tests
    })
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def register(client, name, email, password, role="patient"):
    return client.post("/auth/register", data={
        "name": name,
        "email": email,
        "password": password,
        "confirm_password": password,
        "role": role
    }, follow_redirects=True)

def login(client, email, password):
    return client.post("/auth/login", data={
        "email": email,
        "password": password
    }, follow_redirects=True)

def test_register_new_user(client):
    response = register(client, "Alice", "alice@example.com", "secret123")
    assert b"Registration successful" in response.data
    user = User.query.filter_by(email="alice@example.com").first()
    assert user is not None
    assert user.role == "patient"

def test_register_duplicate_email(client):
    register(client, "Alice", "alice@example.com", "secret123")
    response = register(client, "Alice2", "alice@example.com", "secret123")
    assert b"Email already exists" in response.data

def test_login_success(client):
    register(client, "Bob", "bob@example.com", "pass123")
    response = login(client, "bob@example.com", "pass123")
    assert b"Welcome" in response.data

def test_login_wrong_password(client):
    register(client, "Eve", "eve@example.com", "correct")
    response = login(client, "eve@example.com", "wrong")
    assert b"Invalid email or password" in response.data
