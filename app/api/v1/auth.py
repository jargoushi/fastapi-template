from fastapi import APIRouter, Depends

from app.schemas import (
    UserLogin,
    UserCreate,
    UserResponse,
    Token,
    ResponseBase,
)
from app.services import auth_service
from app.api.deps import get_current_user
from app.models import User

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post("/login", response_model=ResponseBase[dict])
async def login(data: UserLogin):
    """
    用户登录

    - **email**: 邮箱
    - **password**: 密码
    """
    result = await auth_service.login(data.email, data.password)
    return ResponseBase(
        data={
            "user": UserResponse.model_validate(result["user"]),
            "tokens": result["tokens"],
        }
    )


@router.post("/register", response_model=ResponseBase[dict])
async def register(data: UserCreate):
    """
    用户注册

    - **username**: 用户名（2-50字符）
    - **email**: 邮箱
    - **password**: 密码（6-50字符）
    """
    result = await auth_service.register(data)
    return ResponseBase(
        data={
            "user": UserResponse.model_validate(result["user"]),
            "tokens": result["tokens"],
        }
    )


@router.post("/logout", response_model=ResponseBase)
async def logout(current_user: User = Depends(get_current_user)):
    """退出登录"""
    # 实际项目中可以将 token 加入黑名单
    return ResponseBase(message="退出成功")


@router.get("/me", response_model=ResponseBase[UserResponse])
async def get_me(current_user: User = Depends(get_current_user)):
    """获取当前用户信息"""
    return ResponseBase(data=UserResponse.model_validate(current_user))
