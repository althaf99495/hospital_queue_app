from flask import Blueprint, render_template
from flask_login import login_required
from app.utils.decorators import role_required

doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/dashboard')
@login_required
@role_required('doctor')
def doctor_dashboard():
    return render_template('doctor_dashboard.html')
