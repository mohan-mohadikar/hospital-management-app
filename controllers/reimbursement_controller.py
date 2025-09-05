from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity
from services.reimbursement_service import reimbursement_service
from services.user_service import user_service
from schemas.reimbursement_schema import ReimbursementSchema
from utils.decorators import roles_required
from utils.feature_flags import is_feature_enabled

reimb_bp = Blueprint("reimbursements", __name__)


@reimb_bp.route("/", methods=["POST"])
@roles_required("member")
def submit_claim():
    # feature-flag check to prevent bleeding
    if not is_feature_enabled("reimbursements"):
        return {"message": "reimbursements feature is disabled"}, 403

    data = request.get_json() or {}
    amount = data.get("amount")
    currency = data.get("currency", "INR")
    receipt_url = data.get("receipt_url")
    description = data.get("description")
    member = user_service.get_user(get_jwt_identity())
    claim = reimbursement_service.submit_claim(member, amount, currency, receipt_url, description)
    return ReimbursementSchema().dump(claim), 201


@reimb_bp.route("/my", methods=["GET"])
@roles_required("member")
def my_claims():
    if not is_feature_enabled("reimbursements"):
        return {"message": "reimbursements feature is disabled"}, 403
    member = user_service.get_user(get_jwt_identity())
    claims = reimbursement_service.list_for_member(member.id)
    return ReimbursementSchema(many=True).dump(claims), 200


@reimb_bp.route("/all", methods=["GET"])
@roles_required("admin")
def list_all_claims():
    claims = reimbursement_service.list_all(user_service.get_user(get_jwt_identity()))
    return ReimbursementSchema(many=True).dump(claims), 200


@reimb_bp.route("/<int:claim_id>/review", methods=["POST"])
@roles_required("admin")
def review_claim(claim_id):
    data = request.get_json() or {}
    action = data.get("action")  # 'approve' or 'reject'
    admin = user_service.get_user(get_jwt_identity())
    try:
        claim = reimbursement_service.review_claim(admin, claim_id, action)
    except Exception as e:
        return {"message": str(e)}, 400
    return ReimbursementSchema().dump(claim), 200