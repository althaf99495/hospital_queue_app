from app.utils.redis_queue import add_to_queue, get_queue, pop_next, remove_from_queue

def test_redis_queue_flow(app):
    with app.app_context():
        r = app.redis
        r.flushall()  # start clean
        doc_id = 1

        # add patients to queue
        add_to_queue(doc_id, 10)
        add_to_queue(doc_id, 20)
        add_to_queue(doc_id, 30)

        q = get_queue(doc_id)
        assert q == [10, 20, 30]

        # pop first
        first = pop_next(doc_id)
        assert first == 10

        # remove specific
        remove_from_queue(doc_id, 30)
        q2 = get_queue(doc_id)
        assert q2 == [20]
