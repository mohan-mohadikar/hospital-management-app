from repositories.reimbursement_repository import ReimbursementRepository
from models.reimbursement import ReimbursementStatus
from models.user import UserRole
from datetime import datetime


class ReimbursementService:
    def submit_claim(self, member, amount, currency="INR", receipt_url=None, description=None):
        if member.role != UserRole.member:
            raise PermissionError("Only members can submit reimbursement claims")
        return ReimbursementRepository.create_claim(member.id, amount, currency, receipt_url, description)

    def list_for_member(self, member_id):
        return ReimbursementRepository.list_for_member(member_id)

    def list_all(self, user):
        if user.role != UserRole.admin:
            raise PermissionError("Only admin can view all claims")
        return ReimbursementRepository.list_all()

    def review_claim(self, admin_user, claim_id, action: str):
        if admin_user.role != UserRole.admin:
            raise PermissionError("Only admin can review claims")

        claim = ReimbursementRepository.find_by_id(claim_id)
        if not claim:
            raise ValueError("Claim not found")

        if action not in ("approve", "reject"):
            raise ValueError("Invalid action")

        claim.status = ReimbursementStatus.approved if action == "approve" else ReimbursementStatus.rejected
        claim.reviewed_by = admin_user.id
        claim.reviewed_at = datetime.utcnow()
        return ReimbursementRepository.update_claim(claim)


reimbursement_service = ReimbursementService()
