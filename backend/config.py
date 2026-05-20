import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret")
    JWT_ACCESS_TOKEN_EXPIRES = 86400  # 24 hours

    # Zeabur / Heroku may inject "postgres://" but SQLAlchemy 1.4+ requires "postgresql://"
    _db_url = os.getenv("DATABASE_URL", "sqlite:///app.db")
    if _db_url.startswith("postgres://"):
        _db_url = "postgresql://" + _db_url[len("postgres://"):]
    SQLALCHEMY_DATABASE_URI = _db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }

    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")
    DEFAULT_QUOTA = int(os.getenv("DEFAULT_QUOTA", "10000"))

    # AI provider registry — any provider with a non-empty API key is auto-enabled.
    AI_PROVIDERS = {}

    if os.getenv("OPENAI_API_KEY"):
        AI_PROVIDERS["openai"] = {
            "api_key": os.getenv("OPENAI_API_KEY"),
            "base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "display_name": "OpenAI",
        }

    if os.getenv("GEMINI_API_KEY"):
        AI_PROVIDERS["gemini"] = {
            "api_key": os.getenv("GEMINI_API_KEY"),
            "base_url": os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/"),
            "model": os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            "display_name": "Gemini",
        }

    if os.getenv("CLAUDE_API_KEY"):
        AI_PROVIDERS["claude"] = {
            "api_key": os.getenv("CLAUDE_API_KEY"),
            "base_url": os.getenv("CLAUDE_BASE_URL", "https://api.anthropic.com/v1"),
            "model": os.getenv("CLAUDE_MODEL", "claude-sonnet-4"),
            "display_name": "Claude",
        }

    if os.getenv("DEEPSEEK_API_KEY"):
        AI_PROVIDERS["deepseek"] = {
            "api_key": os.getenv("DEEPSEEK_API_KEY"),
            "base_url": os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
            "model": os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            "display_name": "DeepSeek",
        }
