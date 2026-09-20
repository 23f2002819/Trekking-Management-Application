from werkzeug.security import generate_password_hash
from app import app
from models import db, User

def init():
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(role='admin').first():
            admin_user = User(
                name='Soumyodip',
                email='sbsb96745@gmail.com',
                password=generate_password_hash('sb321'),
                role='admin'
            )
            db.session.add(admin_user)
            db.session.commit()

init()