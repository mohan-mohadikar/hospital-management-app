from flask import Blueprint, request
from services.department_service import department_service
from schemas.department_schema import DepartmentSchema
from schemas.user_schema import UserSchema
from utils.decorators import roles_required

departments_bp = Blueprint("departments", __name__)


@departments_bp.route("/", methods=["POST"])
@roles_required("admin")
def create_department():
    data = request.get_json() or {}
    name = data.get("name")
    dept = department_service.create_department(name)
    return DepartmentSchema().dump(dept), 201


@departments_bp.route("/", methods=["GET"])
@roles_required("admin")
def list_departments():
    depts = department_service.list_departments()
    return DepartmentSchema(many=True).dump(depts), 200


@departments_bp.route("/onboard-doctor", methods=["POST"])
@roles_required("admin")
def onboard_doctor():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    doctor = department_service.onboard_doctor(email, password)
    return UserSchema().dump(doctor), 201


@departments_bp.route("/assign-doctor", methods=["POST"])
@roles_required("admin")
def assign_doctor():
    data = request.get_json() or {}
    doctor_id = data.get("doctor_id")
    dept_id = data.get("dept_id")
    doctor = department_service.assign_doctor(doctor_id, dept_id)
    return UserSchema().dump(doctor), 200
