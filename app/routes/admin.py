from flask import Blueprint, render_template
from flask_login import login_required
from app.utils.decorators import role_required

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/dashboard')
@login_required
@role_required('main_admin', 'staff_admin')
def admin_dashboard():
    return render_template('admin_dashboard.html')

@admin_bp.route('/system-settings')
@login_required
@role_required('main_admin')  # only main admin can access
def system_settings():
    return render_template('system_settings.html')
