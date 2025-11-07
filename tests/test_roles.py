from app.models import User
from app import db

def test_main_admin_access(client, app):
    with app.app_context():
        admin = User(name="Super Admin", email="root@sys.com", role="main_admin")
        admin.set_password("rootpass")
        db.session.add(admin)
        db.session.commit()

    client.post("/auth/login", data={"email": "root@sys.com", "password": "rootpass"}, follow_redirects=True)
    resp = client.get("/admin/system-settings")
    assert resp.status_code == 200
    assert b"System Settings" in resp.data

def test_doctor_access_denied(client, app):
    with app.app_context():
        doc = User(name="Dr. Smith", email="doc@h.com", role="doctor")
        doc.set_password("docpass")
        db.session.add(doc)
        db.session.commit()

    client.post("/auth/login", data={"email": "doc@h.com", "password": "docpass"}, follow_redirects=True)
    resp = client.get("/admin/system-settings", follow_redirects=True)
    # doctor should not have access
    assert resp.status_code in (302, 403)
