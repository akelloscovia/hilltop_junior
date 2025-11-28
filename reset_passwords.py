from app import create_app
from app.extensions import db, bcrypt
from app.models.users import User

app = create_app()

with app.app_context():
    default_password = "12345678!"
    hashed = bcrypt.generate_password_hash(default_password).decode("utf-8")

    users = User.query.all()
    for user in users:
        user.password = hashed

    db.session.commit()
    print(f"Reset passwords for {len(users)} users to '{default_password}'")
