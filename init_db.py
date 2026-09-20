import os
from werkzeug.security import generate_password_hash
from app import app
from models import db, User

def init():
    with app.app_context():
        db.create_all()
        if User.query.filter_by(role='admin').first():
            return
        email = os.environ.get("ADMIN_EMAIL")
        password = os.environ.get("ADMIN_PASSWORD")
        if not email or not password:
            print("ADMIN_EMAIL / ADMIN_PASSWORD not set, skipping admin creation")
            return
        db.session.add(User(
            name=os.environ.get("ADMIN_NAME", "Admin"),
            email=email,
            password=generate_password_hash(password),
            role='admin',
        ))
        db.session.commit()

init()