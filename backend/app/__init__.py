from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

from config import Config

db = SQLAlchemy()
jwt = JWTManager()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    from app.api.auth import auth_bp
    from app.api.user import user_bp
    from app.api.rewrite import rewrite_bp
    from app.api.admin import admin_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/user")
    app.register_blueprint(rewrite_bp, url_prefix="/api/rewrite")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")

    with app.app_context():
        db.create_all()
        _ensure_admin(app)

    @app.get("/api/health")
    def health():
        return {"status": "ok"}

    return app


def _ensure_admin(app):
    from app.models.user import User
    username = app.config["ADMIN_USERNAME"]
    if not User.query.filter_by(username=username).first():
        admin = User(
            username=username,
            password_hash=generate_password_hash(app.config["ADMIN_PASSWORD"]),
            is_admin=True,
            quota=999999999,
        )
        db.session.add(admin)
        db.session.commit()
