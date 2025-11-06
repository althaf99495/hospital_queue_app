from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    if not User.query.filter_by(role='main_admin').first():
        admin = User(
            name='Super Admin',
            email='admin@hospital.com',
            role='main_admin'
        )
        admin.set_password('Admin@123')
        db.session.add(admin)
        db.session.commit()
        print("✅ Main Admin created successfully!")
    else:
        print("Main Admin already exists.")
