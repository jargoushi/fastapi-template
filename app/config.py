from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional


class Settings(BaseSettings):
    """
    应用配置类
    使用 pydantic-settings 自动从环境变量加载配置
    """

    # ============ 应用配置 ============
    APP_NAME: str = "Enterprise API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"

    # ============ 数据库配置 ============
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = ""
    DB_NAME: str = "enterprise"

    # ============ JWT 配置 ============
    SECRET_KEY: str = "your-super-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # ============ CORS 配置 ============
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    # ============ 日志配置 ============
    LOG_LEVEL: str = "INFO"

    @property
    def DATABASE_URL(self) -> str:
        """生成 MySQL 数据库连接 URL"""
        return f"mysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def TORTOISE_ORM(self) -> dict:
        """TortoiseORM 配置"""
        return {
            "connections": {"default": self.DATABASE_URL},
            "apps": {
                "models": {
                    "models": ["app.models", "aerich.models"],
                    "default_connection": "default",
                },
            },
        }

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """获取配置单例"""
    return Settings()


settings = get_settings()
