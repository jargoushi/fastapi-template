# 项目创建文档

本文档记录了企业级 FastAPI 后端项目模板的完整创建过程。

## 📋 执行的命令

由于这是一个 Python 项目，主要通过手动创建文件完成。

如果要从零开始，可以使用以下命令：

```bash
# 1. 创建项目目录
mkdir enterprise-fastapi-template
cd enterprise-fastapi-template

# 2. 安装 uv（如果未安装）
# Windows: irm https://astral.sh/uv/install.ps1 | iex
# macOS/Linux: curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. 初始化项目
uv init

# 4. 同步依赖
uv sync

# 5. 复制环境变量
cp .env.example .env

# 6. 启动开发服务器
uv run uvicorn app.main:app --reload

# 7. Docker 启动（可选）
cd docker
docker-compose up -d
```

---

## 📁 手动创建的文件

### 配置文件

| 文件 | 描述 |
|------|------|
| `app/config.py` | 配置管理，使用 pydantic-settings 从环境变量加载 |
| `.env.example` | 环境变量示例 |
| `pyproject.toml` | 项目配置和依赖管理（uv） |

### models/ 目录 - TortoiseORM 模型

| 文件 | 描述 |
|------|------|
| `app/models/base.py` | 基础模型（时间戳、软删除） |
| `app/models/user.py` | 用户模型 |
| `app/models/__init__.py` | 统一导出 |

### schemas/ 目录 - Pydantic Schema

| 文件 | 描述 |
|------|------|
| `app/schemas/response.py` | 统一响应格式（ResponseBase、PaginatedResponse） |
| `app/schemas/user.py` | 用户 Schema（Create、Update、Login、Token） |
| `app/schemas/__init__.py` | 统一导出 |

### core/ 目录 - 核心功能

| 文件 | 描述 |
|------|------|
| `app/core/security.py` | JWT Token 生成/验证、密码哈希 |
| `app/core/exceptions.py` | 自定义异常类、全局异常处理器 |
| `app/core/__init__.py` | 统一导出 |

### services/ 目录 - 业务逻辑

| 文件 | 描述 |
|------|------|
| `app/services/user.py` | UserService（CRUD）+ AuthService（登录注册） |
| `app/services/__init__.py` | 统一导出 |

### api/ 目录 - API 路由

| 文件 | 描述 |
|------|------|
| `app/api/deps.py` | 依赖注入（get_current_user、权限验证） |
| `app/api/v1/auth.py` | 认证路由（登录、注册、登出、获取当前用户） |
| `app/api/v1/users.py` | 用户路由（列表、详情、更新、删除） |
| `app/api/v1/router.py` | 路由聚合 |
| `app/api/v1/__init__.py` | 模块入口 |
| `app/api/__init__.py` | 模块入口 |

### utils/ 目录 - 工具函数

| 文件 | 描述 |
|------|------|
| `app/utils/logger.py` | 日志配置 |
| `app/utils/__init__.py` | 统一导出 |

### 入口文件

| 文件 | 描述 |
|------|------|
| `app/main.py` | FastAPI 应用入口，包含 CORS、路由、ORM 注册 |
| `app/__init__.py` | 模块入口 |

### docker/ 目录 - 容器化配置

| 文件 | 描述 |
|------|------|
| `docker/Dockerfile` | Docker 镜像构建文件（使用 uv） |
| `docker/docker-compose.yml` | 多容器编排（API + MySQL） |

### 文档

| 文件 | 描述 |
|------|------|
| `README.md` | 项目说明文档 |

---

## 🎯 最终目录结构

```
enterprise-fastapi-template/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 入口
│   ├── config.py            # 配置管理
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # 依赖注入
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── router.py    # 路由聚合
│   │       ├── auth.py      # 认证路由
│   │       └── users.py     # 用户路由
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py          # 基础模型
│   │   └── user.py          # 用户模型
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── response.py      # 响应格式
│   │   └── user.py          # 用户 Schema
│   ├── services/
│   │   ├── __init__.py
│   │   └── user.py          # 用户/认证服务
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py      # JWT + 密码
│   │   └── exceptions.py    # 异常处理
│   └── utils/
│       ├── __init__.py
│       └── logger.py        # 日志
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── pyproject.toml           # 项目配置（uv）
├── .env.example
└── README.md
```

---

## 🔗 API 接口列表

| 方法 | 路径 | 描述 | 权限 |
|------|------|------|------|
| POST | /api/v1/auth/login | 用户登录 | 公开 |
| POST | /api/v1/auth/register | 用户注册 | 公开 |
| POST | /api/v1/auth/logout | 退出登录 | 登录 |
| GET | /api/v1/auth/me | 获取当前用户 | 登录 |
| GET | /api/v1/users | 用户列表 | 管理员 |
| GET | /api/v1/users/{id} | 用户详情 | 登录 |
| PUT | /api/v1/users/{id} | 更新用户 | 本人/管理员 |
| DELETE | /api/v1/users/{id} | 删除用户 | 管理员 |

---

## 🚀 使用说明

```bash
# 同步依赖
uv sync

# 本地开发
uv run uvicorn app.main:app --reload

# 安装开发依赖
uv sync --dev

# Docker 部署
cd docker
docker-compose up -d

# 查看 API 文档
# Swagger UI: http://localhost:8000/api/v1/docs
# ReDoc: http://localhost:8000/api/v1/redoc
```
