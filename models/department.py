from extensions import db
from datetime import datetime


class Department(db.Model):
    """Medical department model."""

    __tablename__ = "departments"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    doctors = db.relationship("User", back_populates="department")
