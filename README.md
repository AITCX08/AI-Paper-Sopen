# AI Paper Rewrite

> 🚀 **Live Demo**: [https://smartpaper.zeabur.app/](https://smartpaper.zeabur.app/)

An open-source full-stack platform for AI-assisted academic paper rewriting. Built with Flask + Vue 3, designed for students and researchers who want to refine their writing with the help of large language models.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.5-brightgreen.svg)](https://vuejs.org/)

---

## ✨ Features

- 🔐 **User Auth** — Registration, login with JWT, password change
- 📝 **Paste-to-Rewrite** — Submit text, choose mode (mild / standard / aggressive), get rewritten output
- 📊 **Task History** — Browse all your past rewrite tasks with original/rewritten side-by-side view
- 💎 **Quota System** — Per-user character quota with usage stats
- 🎛️ **Admin Dashboard** — User management, quota recharge, redemption codes
- 🔌 **Multi-Engine Ready** — Configure OpenAI / Gemini / Claude / DeepSeek via environment variables; available engines auto-detected
- 🌐 **REST API** — Clean Flask blueprint structure, easy to extend

---

## 🏗️ Tech Stack

**Backend**
- Python 3.11
- Flask 3.1 + Flask-SQLAlchemy + Flask-JWT-Extended
- SQLite (default) — easy swap for PostgreSQL via `DATABASE_URL`
- OpenAI-compatible SDK (works with any provider exposing the OpenAI API surface)

**Frontend**
- Vue 3 (Composition API) + Vite
- Pinia for state management
- Vue Router 4
- Tailwind CSS

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- An API key from at least one supported provider (OpenAI / Gemini / Claude / DeepSeek)

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                # fill in your secrets and API keys
python run.py                       # listens on http://0.0.0.0:5000
```

Default admin (created on first launch): `admin / admin123` — **change the password immediately**.

### Frontend

```bash
cd frontend
npm install
npm run dev                         # http://localhost:3000
```

Vite is preconfigured to proxy `/api` to `http://localhost:5000`.

### Docker

```bash
docker compose up --build
```

---

## ⚙️ Configuration

Copy `backend/.env.example` to `backend/.env` and configure:

| Variable | Description |
|---|---|
| `SECRET_KEY` | Flask session signing secret |
| `JWT_SECRET_KEY` | JWT signing secret |
| `DATABASE_URL` | DB connection string (default `sqlite:///app.db`) |
| `DEFAULT_QUOTA` | Characters granted to new users (default `10000`) |
| `ADMIN_USERNAME` / `ADMIN_PASSWORD` | Initial admin credentials |
| `OPENAI_API_KEY` / `OPENAI_BASE_URL` / `OPENAI_MODEL` | OpenAI provider |
| `GEMINI_API_KEY` / `GEMINI_BASE_URL` / `GEMINI_MODEL` | Gemini (OpenAI-compatible endpoint) |
| `CLAUDE_API_KEY` / `CLAUDE_BASE_URL` / `CLAUDE_MODEL` | Claude (OpenAI-compatible endpoint) |
| `DEEPSEEK_API_KEY` / `DEEPSEEK_BASE_URL` / `DEEPSEEK_MODEL` | DeepSeek |

Any provider with a non-empty `*_API_KEY` is auto-enabled and appears in the frontend selector.

---

## 📡 API Overview

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Create account |
| POST | `/api/auth/login` | Login, returns JWT |
| GET  | `/api/auth/me` | Current user info |
| GET  | `/api/rewrite/providers` | List enabled providers |
| POST | `/api/rewrite/submit` | Submit rewrite task |
| GET  | `/api/rewrite/tasks` | List tasks (paginated) |
| GET  | `/api/rewrite/tasks/:id` | Task detail |
| POST | `/api/user/redeem` | Redeem code for quota |
| POST | `/api/user/change-password` | Change password |
| GET  | `/api/admin/users` | (admin) List users |
| POST | `/api/admin/users/:id/recharge` | (admin) Recharge quota |
| POST | `/api/admin/redeem-codes` | (admin) Generate codes |

---

## 📁 Project Structure

```
AI-Paper-Sopen/
├── backend/
│   ├── run.py                     # Flask entry point
│   ├── config.py                  # Loads .env into Flask config
│   ├── requirements.txt
│   ├── .env.example
│   └── app/
│       ├── __init__.py            # App factory
│       ├── api/
│       │   ├── auth.py            # Auth routes
│       │   ├── user.py            # User routes
│       │   ├── rewrite.py         # Rewrite routes
│       │   └── admin.py           # Admin routes
│       ├── models/
│       │   ├── user.py
│       │   ├── task.py
│       │   └── redeem_code.py
│       ├── services/
│       │   └── ai_provider.py     # Provider abstraction
│       └── utils/
│           └── decorators.py      # JWT/admin decorators
└── frontend/
    ├── package.json
    ├── vite.config.js
    └── src/
        ├── main.js
        ├── App.vue
        ├── router/
        ├── store/
        ├── api.js
        └── views/                 # Login, Home, Rewrite, History, etc.
```

---

## 🤝 Contributing

PRs welcome! See [CONTRIBUTING.md](./CONTRIBUTING.md). Some good first issues:

- Add more AI providers (Mistral, Together, Groq …)
- Improve the diff viewer on the task detail page
- Add E2E tests (Playwright)
- i18n for the frontend

---

## 📜 License

MIT — see [LICENSE](./LICENSE).

---

## 🔗 Links

- **Live Demo**: [https://smartpaper.zeabur.app/](https://smartpaper.zeabur.app/)
- **Issues**: [GitHub Issues](https://github.com/AITCX08/AI-Paper-Sopen/issues)
