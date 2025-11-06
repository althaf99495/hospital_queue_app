def test_main_admin_access(client, app):
    from app.models import User
    with app.app_context():
        admin = User(name="Super Admin", email="root@sys.com", role="main_admin")
        admin.set_password("rootpass")
        db.session.add(admin)
        db.session.commit()

    client.post("/auth/login", data={"email": "root@sys.com", "password": "rootpass"})
    resp = client.get("/admin/system-settings")
    assert resp.status_code == 200  # accessible

def test_doctor_access_denied(client, app):
    from app.models import User
    with app.app_context():
        doc = User(name="Doc", email="doc@h.com", role="doctor")
        doc.set_password("docpass")
        db.session.add(doc)
        db.session.commit()

    client.post("/auth/login", data={"email": "doc@h.com", "password": "docpass"})
    resp = client.get("/admin/system-settings")
    assert resp.status_code == 403  # forbidden
