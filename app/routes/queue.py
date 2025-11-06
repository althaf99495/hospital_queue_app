from flask import Blueprint

queue_bp = Blueprint('queue', __name__)

@queue_bp.route('/')
def queue_home():
    return "Queue system will be here!"
