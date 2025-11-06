from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import current_user, login_required
from app import db
from app.models import Appointment
import json

queue_bp = Blueprint('queue', __name__)

@queue_bp.route('/book', methods=['GET', 'POST'])
@login_required
def book():
    if request.method == 'POST':
        doctor_id = request.form['doctor_id']
        date = request.form['date']
        time = request.form['time']

        appt = Appointment(patient_id=current_user.id,
                           doctor_id=doctor_id,
                           date=date,
                           time=time)
        db.session.add(appt)
        db.session.commit()

        # Push to Redis queue
        current_user._get_current_object().app.redis.lpush(f'doctor:{doctor_id}:queue', appt.id)
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('queue.my_appointments'))

    # In real app, list doctors dynamically
    doctors = db.session.query(Appointment.doctor_id).distinct()
    return render_template('book.html', doctors=doctors)

@queue_bp.route('/doctor/queue')
@login_required
def doctor_queue():
    key = f'doctor:{current_user.id}:queue'
    queue = [appt_id.decode() for appt_id in current_user._get_current_object().app.redis.lrange(key, 0, -1)]
    appointments = Appointment.query.filter(Appointment.id.in_(queue)).all()
    return render_template('doctor_queue.html', appointments=appointments)
