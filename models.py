from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='user') # 'user' or 'owner'
    bookings = db.relationship('Booking', backref='user', lazy=True)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    sport = db.Column(db.String(50), nullable=False) # 'Cricket' or 'Football'
    slot_time = db.Column(db.String(100), nullable=False) # Format: "YYYY-MM-DD HH:MM"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def is_past(self):
        # Helper to check if the slot is in the past
        slot_dt = datetime.strptime(self.slot_time, "%Y-%m-%d %H:%M")
        return slot_dt < datetime.now()
