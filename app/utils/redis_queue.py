from flask import current_app

def queue_key(doctor_id):
    return f"doctor:{doctor_id}:queue"

def add_to_queue(doctor_id, patient_id):
    """Push patient id to the end of doctor's queue (FIFO)"""
    r = current_app.redis
    r.rpush(queue_key(doctor_id), str(patient_id))

def get_queue(doctor_id):
    r = current_app.redis
    items = r.lrange(queue_key(doctor_id), 0, -1)
    return [int(i) for i in items] if items else []

def pop_next(doctor_id):
    r = current_app.redis
    item = r.lpop(queue_key(doctor_id))
    return int(item) if item is not None else None

def remove_from_queue(doctor_id, patient_id):
    r = current_app.redis
    r.lrem(queue_key(doctor_id), 0, str(patient_id))
