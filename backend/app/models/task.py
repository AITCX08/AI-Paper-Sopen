from datetime import datetime

from app import db


class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    provider = db.Column(db.String(32), nullable=False)
    mode = db.Column(db.String(16), nullable=False, default="standard")
    original_text = db.Column(db.Text, nullable=False)
    rewritten_text = db.Column(db.Text, default="")
    char_count = db.Column(db.Integer, default=0, nullable=False)
    status = db.Column(db.String(16), default="pending", nullable=False)  # pending|running|done|failed
    error_message = db.Column(db.String(512), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    completed_at = db.Column(db.DateTime, nullable=True)

    user = db.relationship("User", backref=db.backref("tasks", lazy="dynamic"))

    def to_dict(self, include_text: bool = False) -> dict:
        data = {
            "id": self.id,
            "user_id": self.user_id,
            "provider": self.provider,
            "mode": self.mode,
            "char_count": self.char_count,
            "status": self.status,
            "error_message": self.error_message,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
        }
        if include_text:
            data["original_text"] = self.original_text
            data["rewritten_text"] = self.rewritten_text
        return data
