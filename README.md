# Enterprise FastAPI Template

企业级 FastAPI 后端项目模板，集成了现代 Python 后端开发最佳实践。

## 🚀 技术栈

- **框架**: FastAPI
- **ORM**: TortoiseORM (异步)
- **数据库**: MySQL 8.0
- **认证**: JWT (python-jose)
- **包管理**: uv
- **容器化**: Docker + Docker Compose

## 📁 项目结构

```
enterprise-fastapi-template/
├── app/
│   ├── main.py              # 应用入口
│   ├── config.py            # 配置管理
│   ├── api/                 # API 路由
│   │   ├── deps.py          # 依赖注入
│   │   └── v1/              # API v1
│   │       ├── auth.py      # 认证路由
│   │       ├── users.py     # 用户路由
│   │       └── router.py    # 路由聚合
│   ├── models/              # TortoiseORM 模型
│   │   ├── base.py          # 基础模型（软删除）
│   │   └── user.py          # 用户模型
│   ├── schemas/             # Pydantic Schema
│   │   ├── response.py      # 响应格式
│   │   └── user.py          # 用户 Schema
│   ├── services/            # 业务逻辑
│   │   └── user.py          # 用户/认证服务
│   ├── core/                # 核心功能
│   │   ├── security.py      # JWT + 密码
│   │   └── exceptions.py    # 异常处理
│   └── utils/               # 工具函数
│       └── logger.py        # 日志配置
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── pyproject.toml           # 项目配置
└── .env.example
```

## 🛠️ 快速开始

### 安装 uv

```bash
# Windows (PowerShell)
irm https://astral.sh/uv/install.ps1 | iex

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 本地开发

```bash
# 同步依赖（自动创建虚拟环境）
uv sync

# 复制环境变量
cp .env.example .env

# 启动开发服务器
uv run uvicorn app.main:app --reload

# 安装开发依赖（pytest、ruff、mypy）
uv sync --dev
```

### Docker 部署

```bash
cd docker
docker-compose up -d
```

## 📚 API 文档

- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

## 🔐 API 接口

| 方法 | 路径 | 描述 |
|------|------|------|
| POST | /api/v1/auth/login | 用户登录 |
| POST | /api/v1/auth/register | 用户注册 |
| POST | /api/v1/auth/logout | 退出登录 |
| GET | /api/v1/auth/me | 获取当前用户 |
| GET | /api/v1/users | 用户列表（管理员） |
| GET | /api/v1/users/{id} | 用户详情 |
| PUT | /api/v1/users/{id} | 更新用户 |
| DELETE | /api/v1/users/{id} | 删除用户（管理员） |

## 📝 License

MIT
