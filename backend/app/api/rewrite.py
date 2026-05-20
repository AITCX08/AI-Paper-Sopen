from datetime import datetime

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app import db
from app.models.task import Task
from app.services import ai_provider
from app.utils.decorators import get_current_user

rewrite_bp = Blueprint("rewrite", __name__)

VALID_MODES = {"mild", "standard", "aggressive"}


@rewrite_bp.get("/providers")
def providers():
    return jsonify({"providers": ai_provider.get_available_providers()})


@rewrite_bp.post("/submit")
@jwt_required()
def submit():
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found."}), 404

    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    provider_name = (data.get("provider") or "").strip()
    mode = (data.get("mode") or "standard").strip()

    if not text:
        return jsonify({"message": "Text is required."}), 400
    if mode not in VALID_MODES:
        return jsonify({"message": "Invalid mode."}), 400

    available = {p["name"] for p in ai_provider.get_available_providers()}
    if not available:
        return jsonify({"message": "No providers are configured. Please contact the administrator."}), 503
    if provider_name not in available:
        return jsonify({"message": "Selected provider is not available."}), 400

    char_count = len(text)
    if not user.consume_quota(char_count):
        return jsonify({"message": "Insufficient quota."}), 402

    task = Task(
        user_id=user.id,
        provider=provider_name,
        mode=mode,
        original_text=text,
        char_count=char_count,
        status="running",
    )
    db.session.add(task)
    db.session.commit()

    try:
        rewritten = ai_provider.rewrite_text(text, provider_name, mode)
        task.rewritten_text = rewritten
        task.status = "done"
        task.completed_at = datetime.utcnow()
    except Exception as exc:
        user.add_quota(char_count)  # refund on failure
        task.status = "failed"
        task.error_message = str(exc)[:512]
    db.session.commit()

    return jsonify({"task": task.to_dict(include_text=True), "user": user.to_dict()})


@rewrite_bp.get("/tasks")
@jwt_required()
def list_tasks():
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found."}), 404

    page = max(int(request.args.get("page", 1)), 1)
    per_page = min(max(int(request.args.get("per_page", 20)), 1), 100)

    q = Task.query.filter_by(user_id=user.id).order_by(Task.created_at.desc())
    pagination = q.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        "items": [t.to_dict() for t in pagination.items],
        "total": pagination.total,
        "page": page,
        "per_page": per_page,
        "pages": pagination.pages,
    })


@rewrite_bp.get("/tasks/<int:task_id>")
@jwt_required()
def task_detail(task_id: int):
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found."}), 404

    task = Task.query.get(task_id)
    if not task or (task.user_id != user.id and not user.is_admin):
        return jsonify({"message": "Task not found."}), 404

    return jsonify(task.to_dict(include_text=True))
