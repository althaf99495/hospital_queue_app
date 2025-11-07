from app.models import User
from app import db

def register(client, name, email, password):
    return client.post("/auth/register", data={
        "name": name,
        "email": email,
        "password": password
    }, follow_redirects=True)

def login(client, email, password):
    return client.post("/auth/login", data={
        "email": email,
        "password": password
    }, follow_redirects=True)

def test_register_new_user(client, app):
    response = register(client, "Alice", "alice@example.com", "secret123")
    assert b"Registration successful" in response.data
    with app.app_context():
        assert User.query.filter_by(email="alice@example.com").first()

def test_register_duplicate_email(client):
    register(client, "Bob", "bob@example.com", "pass123")
    response = register(client, "Bob", "bob@example.com", "pass123")
    assert b"Email already exists" in response.data

def test_login_success(client, app):
    with app.app_context():
        u = User(name="Charlie", email="charlie@example.com", role="patient")
        u.set_password("mypassword")
        db.session.add(u)
        db.session.commit()

    response = login(client, "charlie@example.com", "mypassword")
    assert b"Welcome" in response.data

def test_login_wrong_password(client, app):
    with app.app_context():
        u = User(name="Eve", email="eve@example.com", role="patient")
        u.set_password("right")
        db.session.add(u)
        db.session.commit()

    response = login(client, "eve@example.com", "wrong")
    assert b"Invalid email or password" in response.data
