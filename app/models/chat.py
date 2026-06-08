from app.extensions import db
from datetime import datetime


class Message(db.Model):
    __tablename__ = 'messages'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    admin_id = db.Column(db.Integer, default=1)
    message_text = db.Column(db.Text, nullable=False)
    sent_by = db.Column(db.String(10), nullable=False)
    payment_context = db.Column(db.String(255))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
