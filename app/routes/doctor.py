from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app.utils.decorators import role_required
from app.utils.redis_queue import get_queue, pop_next, remove_from_queue
from app.models import Appointment, User
from app import db

doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/dashboard')
@login_required
@role_required('doctor')
def doctor_dashboard():
    # show queue for current doctor
    appt_ids = get_queue(current_user.id)
    appointments = Appointment.query.filter(Appointment.id.in_(appt_ids)).all() if appt_ids else []
    return render_template('doctor_dashboard.html', appointments=appointments, queue_ids=appt_ids)

@doctor_bp.route('/call/<int:appt_id>', methods=['POST'])
@login_required
@role_required('doctor')
def call_patient(appt_id):
    # mark appointment active
    appt = Appointment.query.get_or_404(appt_id)
    if appt.doctor_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('doctor.doctor_dashboard'))
    appt.status = 'active'
    db.session.commit()
    flash('Patient called', 'info')
    return redirect(url_for('doctor.doctor_dashboard'))

@doctor_bp.route('/done/<int:appt_id>', methods=['POST'])
@login_required
@role_required('doctor')
def finish_patient(appt_id):
    appt = Appointment.query.get_or_404(appt_id)
    if appt.doctor_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('doctor.doctor_dashboard'))
    appt.status = 'done'
    db.session.commit()
    # remove from redis queue in case still present
    remove_from_queue(current_user.id, appt.patient_id)
    flash('Marked done', 'success')
    return redirect(url_for('doctor.doctor_dashboard'))
