# AI 论文改写平台

> 🚀 **在线体验**：[https://smartpaper.zeabur.app/](https://smartpaper.zeabur.app/)

一个开源的全栈论文 AI 辅助改写平台，基于 Flask + Vue 3 构建。面向需要借助大语言模型对学术文本进行润色、改写的学生与研究者。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.5-brightgreen.svg)](https://vuejs.org/)

---

## ✨ 功能特性

- 🔐 **账户体系** — 注册、JWT 登录、修改密码
- 📝 **粘贴即改写** — 粘贴文本，选择改写强度（轻度润色 / 标准改写 / 深度重构），一键生成
- 📊 **任务历史** — 全部改写任务可查，原文与结果左右对照
- 💎 **额度管理** — 每用户独立的字符额度，使用量统计
- 🎛️ **后台管理** — 用户管理、额度充值、兑换码生成
- 🔌 **多引擎接入** — 通过环境变量配置 OpenAI / Gemini / Claude / DeepSeek，已配置 Key 的引擎自动出现在前端选择列表
- 🌐 **REST API** — Flask Blueprint 干净分层，方便扩展

---

## 🏗️ 技术栈

**后端**
- Python 3.11
- Flask 3.1 + Flask-SQLAlchemy + Flask-JWT-Extended
- SQLite（默认）— 通过 `DATABASE_URL` 一键切换 PostgreSQL
- OpenAI SDK（兼容任何暴露 OpenAI 接口规范的服务商）

**前端**
- Vue 3（组合式 API）+ Vite
- Pinia 状态管理
- Vue Router 4
- Tailwind CSS

---

## 🚀 快速开始

### 环境要求

- Python 3.11+
- Node.js 18+
- 至少一个受支持服务商的 API Key（OpenAI / Gemini / Claude / DeepSeek 任一）

### 后端

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                # 填入密钥与 API Key
python run.py                       # 监听 http://0.0.0.0:5000
```

首次启动自动创建管理员：账号 `admin` / 密码 `admin123` —— **请立即修改**。

### 前端

```bash
cd frontend
npm install
npm run dev                         # http://localhost:3000
```

Vite 已配置 `/api` 代理到 `http://localhost:5000`，无需额外设置。

### Docker 一键启动

```bash
docker compose up --build
```

---

## ⚙️ 环境变量配置

将 `backend/.env.example` 复制为 `backend/.env` 后修改：

| 变量名 | 说明 |
|---|---|
| `SECRET_KEY` | Flask session 签名密钥 |
| `JWT_SECRET_KEY` | JWT 签名密钥 |
| `DATABASE_URL` | 数据库连接串（默认 `sqlite:///app.db`） |
| `DEFAULT_QUOTA` | 新注册用户赠送字符数（默认 `10000`） |
| `ADMIN_USERNAME` / `ADMIN_PASSWORD` | 初始管理员账密 |
| `OPENAI_API_KEY` / `OPENAI_BASE_URL` / `OPENAI_MODEL` | OpenAI 引擎 |
| `GEMINI_API_KEY` / `GEMINI_BASE_URL` / `GEMINI_MODEL` | Gemini（OpenAI 兼容接口） |
| `CLAUDE_API_KEY` / `CLAUDE_BASE_URL` / `CLAUDE_MODEL` | Claude（OpenAI 兼容接口） |
| `DEEPSEEK_API_KEY` / `DEEPSEEK_BASE_URL` / `DEEPSEEK_MODEL` | DeepSeek |

任一引擎的 `*_API_KEY` 非空则自动启用，并在前端选择列表里出现。

---

## 📡 API 一览

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/auth/register` | 注册账号 |
| POST | `/api/auth/login` | 登录，返回 JWT |
| GET  | `/api/auth/me` | 获取当前用户信息 |
| GET  | `/api/rewrite/providers` | 已启用引擎列表 |
| POST | `/api/rewrite/submit` | 提交改写任务 |
| GET  | `/api/rewrite/tasks` | 任务列表（分页） |
| GET  | `/api/rewrite/tasks/:id` | 任务详情 |
| POST | `/api/user/redeem` | 兑换码充值 |
| POST | `/api/user/change-password` | 修改密码 |
| GET  | `/api/admin/users` | （管理员）用户列表 |
| POST | `/api/admin/users/:id/recharge` | （管理员）为用户充值 |
| POST | `/api/admin/redeem-codes` | （管理员）生成兑换码 |

---

## 📁 目录结构

```
AI-Paper-Sopen/
├── backend/
│   ├── run.py                     # Flask 启动入口
│   ├── config.py                  # 加载 .env 到 Flask config
│   ├── requirements.txt
│   ├── .env.example
│   └── app/
│       ├── __init__.py            # 应用工厂
│       ├── api/
│       │   ├── auth.py            # 认证路由
│       │   ├── user.py            # 用户路由
│       │   ├── rewrite.py         # 改写路由
│       │   └── admin.py           # 管理员路由
│       ├── models/
│       │   ├── user.py
│       │   ├── task.py
│       │   └── redeem_code.py
│       ├── services/
│       │   └── ai_provider.py     # AI 引擎抽象层
│       └── utils/
│           └── decorators.py      # JWT / 管理员鉴权
└── frontend/
    ├── package.json
    ├── vite.config.js
    └── src/
        ├── main.js
        ├── App.vue
        ├── router/
        ├── store/
        ├── api.js
        └── views/                 # 登录、首页、改写、历史等
```

---

## 🤝 参与贡献

欢迎提 PR！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。一些适合上手的方向：

- 接入更多 AI 引擎（Mistral / Together / Groq …）
- 优化任务详情页的差异对比组件
- 补充端到端测试（Playwright）
- 前端国际化

---

## 📜 许可证

MIT —— 详见 [LICENSE](./LICENSE)。

---

## 🔗 相关链接

- **在线体验**：[https://smartpaper.zeabur.app/](https://smartpaper.zeabur.app/)
- **问题反馈**：[GitHub Issues](https://github.com/AITCX08/AI-Paper-Sopen/issues)
