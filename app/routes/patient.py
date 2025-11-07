from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.utils.decorators import role_required
from app.models import Appointment, User
from app import db
from app.utils.redis_queue import add_to_queue, get_queue

patient_bp = Blueprint('patient', __name__)

@patient_bp.route('/dashboard')
@login_required
@role_required('patient')
def patient_dashboard():
    # show patient's appointments
    appts = Appointment.query.filter_by(patient_id=current_user.id).order_by(Appointment.created_at.desc()).all()
    return render_template('patient_dashboard.html', appointments=appts)

@patient_bp.route('/book', methods=['GET', 'POST'])
@login_required
@role_required('patient')
def book_appointment():
    if request.method == 'POST':
        doctor_id = int(request.form.get('doctor_id'))
        date = request.form.get('date')
        time = request.form.get('time')
        appt = Appointment(patient_id=current_user.id, doctor_id=doctor_id, date=date, time=time, status='waiting')
        db.session.add(appt)
        db.session.commit()
        # push to redis queue
        add_to_queue(doctor_id, current_user.id)
        flash('Appointment booked and added to queue', 'success')
        return redirect(url_for('patient.patient_dashboard'))

    # show list of doctors
    doctors = User.query.filter_by(role='doctor').all()
    return render_template('book.html', doctors=doctors)
