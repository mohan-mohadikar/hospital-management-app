from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity
from services.availability_service import availability_service
from schemas.availability_schema import AvailabilitySchema
from services.user_service import user_service
from utils.decorators import roles_required

availability_bp = Blueprint("availability", __name__)


@availability_bp.route("/", methods=["POST"])
@roles_required("doctor")
def create_availability():
    data = request.get_json() or {}
    start_time = data.get("start_time")
    end_time = data.get("end_time")

    doctor = user_service.get_user_by_id(get_jwt_identity())
    slot = availability_service.create_availability(doctor, start_time, end_time)
    return AvailabilitySchema().dump(slot), 201


@availability_bp.route("/", methods=["GET"])
@roles_required("doctor")
def list_my_availability():
    doctor = user_service.get_user_by_id(get_jwt_identity())
    slots = availability_service.list_for_doctor(doctor.id)
    return AvailabilitySchema(many=True).dump(slots), 200
