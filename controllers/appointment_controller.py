from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity
from services.appointment_service import appointment_service
from services.user_service import user_service
from schemas.appointment_schema import AppointmentSchema
from utils.decorators import roles_required

appointment_bp = Blueprint("appointments", __name__)


@appointment_bp.route("/book", methods=["POST"])
@roles_required("member")
def book_appointment():
    data = request.get_json() or {}
    doctor_id = data.get("doctor_id")
    availability_id = data.get("availability_id")

    member = user_service.get_user_by_id(get_jwt_identity())
    appt = appointment_service.book_appointment(member, doctor_id, availability_id)
    return AppointmentSchema().dump(appt), 201


@appointment_bp.route("/my", methods=["GET"])
@roles_required("member")
def my_appointments():
    member_id = get_jwt_identity()
    appts = appointment_service.list_for_member(member_id)
    return AppointmentSchema(many=True).dump(appts), 200


@appointment_bp.route("/all", methods=["GET"])
@roles_required("admin")
def all_appointments():
    admin = user_service.get_user_by_id(get_jwt_identity())
    appts = appointment_service.list_all(admin)
    return AppointmentSchema(many=True).dump(appts), 200
