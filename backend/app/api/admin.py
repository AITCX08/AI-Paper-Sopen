import secrets
import string

from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash

from app import db
from app.models.redeem_code import RedeemCode
from app.models.task import Task
from app.models.user import User
from app.utils.decorators import admin_required

admin_bp = Blueprint("admin", __name__)


def _generate_code(length: int = 16) -> str:
    alphabet = string.ascii_uppercase + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


@admin_bp.get("/users")
@admin_required
def list_users():
    page = max(int(request.args.get("page", 1)), 1)
    per_page = min(max(int(request.args.get("per_page", 20)), 1), 100)

    pagination = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return jsonify({
        "items": [u.to_dict() for u in pagination.items],
        "total": pagination.total,
        "page": page,
        "per_page": per_page,
        "pages": pagination.pages,
    })


@admin_bp.post("/users/<int:user_id>/recharge")
@admin_required
def recharge(user_id: int):
    data = request.get_json(silent=True) or {}
    amount = int(data.get("amount", 0))
    if amount <= 0:
        return jsonify({"message": "Amount must be positive."}), 400

    user = User.query.get(user_id)
    if not user:
        return jsonify({"message": "User not found."}), 404

    user.add_quota(amount)
    db.session.commit()
    return jsonify({"message": "Recharged.", "user": user.to_dict()})


@admin_bp.delete("/users/<int:user_id>")
@admin_required
def delete_user(user_id: int):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"message": "User not found."}), 404
    if user.is_admin:
        return jsonify({"message": "Cannot delete an admin account."}), 403

    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted."})


@admin_bp.post("/users")
@admin_required
def create_user():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""
    quota = int(data.get("quota", 0))

    if not username or not password:
        return jsonify({"message": "Username and password required."}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({"message": "Username already taken."}), 409

    user = User(
        username=username,
        password_hash=generate_password_hash(password),
        is_admin=False,
        quota=quota,
    )
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201


@admin_bp.post("/redeem-codes")
@admin_required
def generate_codes():
    data = request.get_json(silent=True) or {}
    quota = int(data.get("quota", 0))
    count = max(int(data.get("count", 1)), 1)
    if quota <= 0:
        return jsonify({"message": "Quota must be positive."}), 400

    codes = []
    for _ in range(count):
        code = _generate_code()
        rc = RedeemCode(code=code, quota=quota)
        db.session.add(rc)
        codes.append(rc)
    db.session.commit()

    return jsonify({"items": [c.to_dict() for c in codes]}), 201


@admin_bp.get("/redeem-codes")
@admin_required
def list_codes():
    page = max(int(request.args.get("page", 1)), 1)
    per_page = min(max(int(request.args.get("per_page", 20)), 1), 100)

    pagination = RedeemCode.query.order_by(RedeemCode.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return jsonify({
        "items": [c.to_dict() for c in pagination.items],
        "total": pagination.total,
        "page": page,
        "per_page": per_page,
        "pages": pagination.pages,
    })


@admin_bp.get("/stats")
@admin_required
def stats():
    return jsonify({
        "user_count": User.query.count(),
        "task_count": Task.query.count(),
        "task_done": Task.query.filter_by(status="done").count(),
        "task_failed": Task.query.filter_by(status="failed").count(),
        "redeem_code_count": RedeemCode.query.count(),
    })
