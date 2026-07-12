from flask import Flask
from config import Config
from models import db
from models import Admin
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():

    db.create_all()

    admin = Admin.query.filter_by(username="admin").first()

    if not admin:

        admin = Admin(
            username="admin",
            password=generate_password_hash("admin123")
        )

        db.session.add(admin)
        db.session.commit()

        print("✅ Admin Created")

    else:

        print("✅ Admin Already Exists")

    print("✅ PostgreSQL Tables Created")