from datetime import datetime
from extensions import db


class Appointment(db.Model):
    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    availability_id = db.Column(db.Integer, db.ForeignKey("availabilities.id"), nullable=False)

    booked_at = db.Column(db.DateTime, default=datetime.utcnow)

    member = db.relationship("User", foreign_keys=[member_id], backref="appointments_made")
    doctor = db.relationship("User", foreign_keys=[doctor_id], backref="appointments_received")
    availability = db.relationship("Availability", backref="appointments")
