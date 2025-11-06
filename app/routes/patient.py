from flask import Blueprint, render_template
from flask_login import login_required
from app.utils.decorators import role_required

patient_bp = Blueprint('patient', __name__)

@patient_bp.route('/dashboard')
@login_required
@role_required('patient')
def patient_dashboard():
    return render_template('patient_dashboard.html')
