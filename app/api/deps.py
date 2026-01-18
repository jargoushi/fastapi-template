from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.models import User
from app.core import decode_token
from app.core.exceptions import UnauthorizedException

# HTTP Bearer 认证
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> User:
    """获取当前登录用户"""
    token = credentials.credentials
    payload = decode_token(token)

    if not payload:
        raise UnauthorizedException("无效的 Token")

    if payload.get("type") != "access":
        raise UnauthorizedException("Token 类型错误")

    user_id = int(payload.get("sub"))
    user = await User.active().filter(id=user_id).first()

    if not user:
        raise UnauthorizedException("用户不存在")

    if not user.is_active:
        raise UnauthorizedException("账户已被禁用")

    return user


async def get_current_active_superuser(
    current_user: User = Depends(get_current_user),
) -> User:
    """获取当前管理员用户"""
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="权限不足",
        )
    return current_user


def get_optional_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(
        HTTPBearer(auto_error=False)
    ),
) -> Optional[User]:
    """可选的用户认证（用于公开但需要可选认证的接口）"""
    if not credentials:
        return None

    token = credentials.credentials
    payload = decode_token(token)

    if not payload or payload.get("type") != "access":
        return None

    # 注意：这里返回的是协程，需要在路由中 await
    return User.active().filter(id=int(payload.get("sub"))).first()
