from datetime import datetime

from werkzeug.security import check_password_hash

from app import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)
    quota = db.Column(db.Integer, default=0, nullable=False)
    total_used = db.Column(db.Integer, default=0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def consume_quota(self, amount: int) -> bool:
        if amount <= 0:
            return True
        if self.quota < amount:
            return False
        self.quota -= amount
        self.total_used += amount
        return True

    def add_quota(self, amount: int) -> None:
        if amount > 0:
            self.quota += amount

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "username": self.username,
            "is_admin": self.is_admin,
            "quota": self.quota,
            "total_used": self.total_used,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
