from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Response(db.Model):
    __tablename__ = "responses"

    id = db.Column(db.Integer, primary_key=True)

    age_group = db.Column(db.String(50))
    gender = db.Column(db.String(20))
    occupation = db.Column(db.String(100))

    hobby = db.Column(db.String(100))
    sleep_hours = db.Column(db.String(20))
    exercise = db.Column(db.String(50))
    phone_type = db.Column(db.String(50))

    state = db.Column(db.String(100))
    district = db.Column(db.String(100))
    city = db.Column(db.String(100))
    pincode = db.Column(db.String(20))

    ip_address = db.Column(db.String(100))

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


class Admin(db.Model):
    __tablename__ = "admins"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )