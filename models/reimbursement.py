from datetime import datetime
from extensions import db
import enum


class ReimbursementStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"


class Reimbursement(db.Model):
    __tablename__ = "reimbursements"

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    currency = db.Column(db.String(8), default="INR")
    receipt_url = db.Column(db.String(1024), nullable=True)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.Enum(ReimbursementStatus), default=ReimbursementStatus.pending, nullable=False)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    reviewed_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    reviewed_at = db.Column(db.DateTime, nullable=True)

    member = db.relationship("User", foreign_keys=[member_id], backref="reimbursements_submitted")
    reviewer = db.relationship("User", foreign_keys=[reviewed_by], backref="reimbursements_reviewed")
