from flask import Blueprint, jsonify
from flask_login import login_required, current_user
from app.utils.redis_queue import get_queue, get_queue as _get_queue  # alias to use
from app.models import Appointment, User

queue_bp = Blueprint('queue', __name__)

@queue_bp.route('/view/<int:doctor_id>')
@login_required
def view_queue(doctor_id):
    # returns json of queue patient ids and positions
    ids = get_queue(doctor_id)
    return jsonify({"doctor_id": doctor_id, "queue": ids})
