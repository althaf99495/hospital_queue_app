import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models import User

def test_main_admin_access(client, app):
    with app.app_context():
        admin = User(name="Super Admin", email="root@sys.com", role="main_admin")
        admin.set_password("rootpass")
        db.session.add(admin)
        db.session.commit()

    client.post("/auth/login", data={"email": "root@sys.com", "password": "rootpass"}, follow_redirects=True)
    resp = client.get("/admin/system-settings")
    assert resp.status_code == 200  # accessible

def test_doctor_access_denied(client, app):
    with app.app_context():
        doc = User(name="Doc", email="doc@h.com", role="doctor")
        doc.set_password("docpass")
        db.session.add(doc)
        db.session.commit()

    client.post("/auth/login", data={"email": "doc@h.com", "password": "docpass"}, follow_redirects=True)
    resp = client.get("/admin/system-settings")
    assert resp.status_code == 403  # forbidden
