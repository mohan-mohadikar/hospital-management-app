from flask import Blueprint, request, current_app
from services.user_service import user_service
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    """Register endpoint. Expects JSON {email, password, role (optional)}."""
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    try:
        user = user_service.register(email, password, role)

    except Exception as e:
        current_app.logger.error(f"Register error: {e}")
        return {"message": "error", "detail": str(e)}, 400

    return {"message": "registered", "user": user.to_dict()}, 201


@auth_bp.route("/login", methods=["POST"])
def login():
    """Login endpoint. Returns access token."""
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    user = user_service.authenticate(email, password)

    if not user:
        return {"message": "Invalid credentials"}, 401

    additional_claims = {"role": user.role.value}
    access_token = create_access_token(identity=user.id, additional_claims=additional_claims)

    return {"access_token": access_token}, 200
