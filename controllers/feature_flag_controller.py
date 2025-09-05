from flask import Blueprint, request
from repositories.feature_flag_repository import FeatureFlagRepository
from utils.decorators import roles_required
from models.feature_flag import FeatureFlag

flags_bp = Blueprint("flags", __name__)


@flags_bp.route("/", methods=["GET"])
@roles_required("admin")
def list_flags():
    # return all flags
    flags = FeatureFlag.query.all()
    return [{"key": f.key, "enabled": f.enabled, "description": f.description} for f in flags], 200


@flags_bp.route("/<key>", methods=["POST"])
@roles_required("admin")
def set_flag(key):
    data = request.get_json() or {}
    enabled = bool(data.get("enabled", False))
    description = data.get("description")
    f = FeatureFlagRepository.set_flag(key, enabled, description)
    return {"key": f.key, "enabled": f.enabled, "description": f.description}, 200
