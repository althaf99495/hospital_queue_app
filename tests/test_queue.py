from app import db
from app.models import User, Appointment

def test_patient_can_book(client, app):
    with app.app_context():
        doc = User(name="DrA", email="doc@q.com", role="doctor")
        doc.set_password("x")
        pat = User(name="Pat", email="pat@q.com", role="patient")
        pat.set_password("x")
        db.session.add_all([doc, pat])
        db.session.commit()

    client.post("/auth/login", data={"email": "pat@q.com", "password": "x"}, follow_redirects=True)
    resp = client.post("/queue/book",
                       data={"doctor_id": 1, "date": "2025-11-07", "time": "10:00"},
                       follow_redirects=True)
    assert b"Appointment booked successfully" in resp.data

def test_doctor_sees_queue(client, app):
    with app.app_context():
        doc = User(name="DrB", email="drb@q.com", role="doctor")
        doc.set_password("x")
        db.session.add(doc)
        db.session.commit()
    client.post("/auth/login", data={"email": "drb@q.com", "password": "x"}, follow_redirects=True)
    resp = client.get("/queue/doctor/queue")
    assert b"My Queue" in resp.data
