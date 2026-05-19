from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.models.user import User


def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.query.get(int(user_id)) if user_id else None
        if not user or not user.is_admin:
            return jsonify({"message": "Admin privileges required."}), 403
        return fn(*args, **kwargs)

    return wrapper


def get_current_user() -> "User | None":
    user_id = get_jwt_identity()
    if user_id is None:
        return None
    return User.query.get(int(user_id))
