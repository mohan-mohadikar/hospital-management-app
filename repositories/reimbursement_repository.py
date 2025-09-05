from extensions import db
from models.reimbursement import Reimbursement


class ReimbursementRepository:
    @staticmethod
    def create_claim(member_id, amount, currency, receipt_url=None, description=None):
        claim = Reimbursement(
            member_id=member_id,
            amount=amount,
            currency=currency,
            receipt_url=receipt_url,
            description=description,
        )
        db.session.add(claim)
        db.session.commit()
        return claim

    @staticmethod
    def find_by_id(claim_id):
        return Reimbursement.query.get(claim_id)

    @staticmethod
    def list_for_member(member_id):
        return Reimbursement.query.filter_by(member_id=member_id).all()

    @staticmethod
    def list_all():
        return Reimbursement.query.order_by(Reimbursement.submitted_at.desc()).all()

    @staticmethod
    def update_claim(claim: Reimbursement):
        db.session.commit()
        return claim
