from app.routes import main, auth, queue, admin, patient, doctor

app.register_blueprint(main.main_bp)
app.register_blueprint(auth.auth_bp, url_prefix="/auth")
app.register_blueprint(queue.queue_bp, url_prefix="/queue")
app.register_blueprint(admin.admin_bp, url_prefix="/admin")
app.register_blueprint(patient.patient_bp, url_prefix="/patient")
app.register_blueprint(doctor.doctor_bp, url_prefix="/doctor")
