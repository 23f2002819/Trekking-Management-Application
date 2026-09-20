import os


def _db_url():
    url = os.environ.get("DATABASE_URL")
    if url and url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


class Config:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SECRET_KEY = os.environ["SECRET_KEY"]
    RATELIMIT_STORAGE_URI = os.environ.get("REDIS_URL", "memory://")
    SQLALCHEMY_DATABASE_URI = _db_url() or (
        "sqlite:///" + os.path.join(BASE_DIR, "trekking_app.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}