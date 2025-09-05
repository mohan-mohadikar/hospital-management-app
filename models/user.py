from extensions import db
from datetime import datetime
import enum


class UserRole(str, enum.Enum):
    admin = "admin"
    doctor = "doctor"
    member = "member"


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum(UserRole), default=UserRole.member, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=True)
    department = db.relationship("Department", back_populates="doctors")

    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "role": self.role.value,
            "department_id": self.department_id,
        }