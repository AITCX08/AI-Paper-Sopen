from datetime import datetime

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from werkzeug.security import check_password_hash, generate_password_hash

from app import db
from app.models.redeem_code import RedeemCode
from app.utils.decorators import get_current_user

user_bp = Blueprint("user", __name__)


@user_bp.get("/profile")
@jwt_required()
def profile():
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found."}), 404
    return jsonify(user.to_dict())


@user_bp.post("/redeem")
@jwt_required()
def redeem():
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found."}), 404

    data = request.get_json(silent=True) or {}
    code = (data.get("code") or "").strip()
    if not code:
        return jsonify({"message": "Redeem code required."}), 400

    rc = RedeemCode.query.filter_by(code=code).first()
    if not rc:
        return jsonify({"message": "Invalid code."}), 404
    if rc.used_by is not None:
        return jsonify({"message": "This code has already been used."}), 409

    rc.used_by = user.id
    rc.used_at = datetime.utcnow()
    user.add_quota(rc.quota)
    db.session.commit()

    return jsonify({"message": f"Redeemed {rc.quota} characters.", "user": user.to_dict()})


@user_bp.post("/change-password")
@jwt_required()
def change_password():
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found."}), 404

    data = request.get_json(silent=True) or {}
    old_password = data.get("old_password") or ""
    new_password = data.get("new_password") or ""

    if not check_password_hash(user.password_hash, old_password):
        return jsonify({"message": "Current password is incorrect."}), 400
    if len(new_password) < 6:
        return jsonify({"message": "New password must be at least 6 characters."}), 400

    user.password_hash = generate_password_hash(new_password)
    db.session.commit()
    return jsonify({"message": "Password updated."})
