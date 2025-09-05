from flask import Blueprint, request, current_app
from services.user_service import user_service
from schemas.user_schema import UserSchema
from utils.decorators import roles_required

users_bp = Blueprint("users", __name__)


@users_bp.route("/", methods=["GET"])
@roles_required("admin")
def list_users():
    current_app.logger.info("Listing users")
    users = user_service.list_users()
    schema = UserSchema(many=True)
    return {"users": schema.dump(users)}, 200


@users_bp.route("/<int:user_id>", methods=["GET"])
@roles_required("admin")
def get_user(user_id):
    user = user_service.get_user(user_id)

    if not user:
        return {"message": "User not found"}, 404

    schema = UserSchema()
    return schema.dump(user), 200


@users_bp.route("/", methods=["POST"])
@roles_required("admin")
def create_user():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "member")

    try:
        user = user_service.create_user(email, password, role)

    except Exception as e:
        return {"message": str(e)}, 400

    return UserSchema().dump(user), 201


@users_bp.route("/<int:user_id>", methods=["PUT"])
@roles_required("admin")
def update_user(user_id):
    data = request.get_json() or {}

    try:
        user = user_service.update_user(user_id, **data)

    except Exception as e:
        return {"message": str(e)}, 400

    return UserSchema().dump(user), 200


@users_bp.route("/<int:user_id>", methods=["DELETE"])
@roles_required("admin")
def delete_user(user_id):
    try:
        user_service.delete_user(user_id)

    except Exception as e:
        return {"message": str(e)}, 400

    return {"message": "User deleted"}, 200
