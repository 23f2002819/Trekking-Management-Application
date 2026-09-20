import os

# app import hone se pehle env set hona zaroori hai
os.environ["SECRET_KEY"] = "test-secret"
os.environ["DATABASE_URL"] = os.environ.get("TEST_DATABASE_URL", "sqlite://")
os.environ.pop("REDIS_URL", None)

import pytest
from app import app as flask_app
from models import db
from extensions import limiter


@pytest.fixture()
def app():
    flask_app.config.update(TESTING=True)
    limiter.enabled = False  # rate-limit ka apna alag test hai
    with flask_app.app_context():
        db.drop_all()
        db.create_all()
        yield flask_app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()