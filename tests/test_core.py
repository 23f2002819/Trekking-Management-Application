from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
from models import db, User, Trek, Booking
from extensions import limiter

PW = "pw12345"


def make_user(email, role="user"):
    u = User(name="T", email=email, password=generate_password_hash(PW),
             role=role, status="active")
    db.session.add(u)
    db.session.commit()
    return u.id


def make_trek(slots=1, status="Open"):
    t = Trek(name="Test Trek", location="Manali", difficulty="Easy", duration=3,
             total_slots=slots, available_slots=slots, status=status,
             start_date=datetime.utcnow() + timedelta(days=10),
             end_date=datetime.utcnow() + timedelta(days=13))
    db.session.add(t)
    db.session.commit()
    return t.id


def login(client, email):
    return client.post("/login", data={"email": email, "password": PW})


def slots(trek_id):
    db.session.expire_all()
    return db.session.get(Trek, trek_id).available_slots


def booked_count(trek_id):
    db.session.expire_all()
    return Booking.query.filter_by(trek_id=trek_id, status="Booked").count()


def test_register_rejects_admin_role(client):
    client.post("/register", data={"name": "Evil", "email": "evil@x.com",
                                   "password": PW, "role": "admin"})
    assert User.query.filter_by(email="evil@x.com").first() is None


def test_login_wrong_password_stays_on_login(client):
    make_user("a@x.com")
    r = client.post("/login", data={"email": "a@x.com", "password": "wrong"})
    assert r.status_code == 302
    assert r.headers["Location"].endswith("/login")


def test_booking_decrements_slot(client):
    make_user("a@x.com")
    tid = make_trek(slots=2)
    login(client, "a@x.com")
    client.get(f"/user/book/{tid}")
    assert slots(tid) == 1
    assert booked_count(tid) == 1


def test_full_trek_cannot_be_booked(client):
    make_user("a@x.com")
    tid = make_trek(slots=1)
    db.session.get(Trek, tid).available_slots = 0
    db.session.commit()
    login(client, "a@x.com")
    client.get(f"/user/book/{tid}")
    assert slots(tid) == 0
    assert booked_count(tid) == 0


def test_last_slot_goes_to_only_one_user(app):
    make_user("a@x.com")
    make_user("b@x.com")
    tid = make_trek(slots=1)
    c1, c2 = app.test_client(), app.test_client()
    login(c1, "a@x.com")
    login(c2, "b@x.com")
    c1.get(f"/user/book/{tid}")
    c2.get(f"/user/book/{tid}")
    assert booked_count(tid) == 1
    assert slots(tid) == 0


def test_double_cancel_restores_slot_once(client):
    make_user("a@x.com")
    tid = make_trek(slots=2)
    login(client, "a@x.com")
    client.get(f"/user/book/{tid}")
    bid = Booking.query.filter_by(trek_id=tid).first().id
    client.get(f"/user/cancel/{bid}")
    client.get(f"/user/cancel/{bid}")
    assert slots(tid) == 2  # purane bug me ye 3 ho jata


def test_login_is_rate_limited(client):
    limiter.enabled = True
    limiter.reset()
    try:
        codes = [client.post("/login", data={"email": "x@x.com", "password": "bad"}).status_code
                 for _ in range(6)]
        assert codes[:5] == [302] * 5
        assert codes[5] == 429
    finally:
        limiter.enabled = False

import os
import threading
import pytest

pg_only = pytest.mark.skipif(
    not os.environ.get("TEST_DATABASE_URL", "").startswith("postgresql"),
    reason="needs Postgres",
)


@pg_only
def test_concurrent_booking_last_slot(app):
    n = 8
    for i in range(n):
        make_user(f"u{i}@x.com")
    tid = make_trek(slots=1)
    clients = []
    for i in range(n):
        c = app.test_client()
        login(c, f"u{i}@x.com")
        clients.append(c)

    barrier = threading.Barrier(n)

    def fire(c):
        barrier.wait()  # sab threads ek saath chhootenge
        c.get(f"/user/book/{tid}")

    threads = [threading.Thread(target=fire, args=(c,)) for c in clients]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert booked_count(tid) == 1
    assert slots(tid) == 0