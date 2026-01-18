from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ============ 请求 Schema ============

class UserCreate(BaseModel):
    """创建用户请求"""

    username: str = Field(..., min_length=2, max_length=50, description="用户名")
    email: EmailStr = Field(..., description="邮箱")
    password: str = Field(..., min_length=6, max_length=50, description="密码")


class UserUpdate(BaseModel):
    """更新用户请求"""

    username: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    avatar: Optional[str] = None
    phone: Optional[str] = Field(None, max_length=20)


class UserLogin(BaseModel):
    """用户登录请求"""

    email: EmailStr = Field(..., description="邮箱")
    password: str = Field(..., description="密码")


class PasswordChange(BaseModel):
    """修改密码请求"""

    old_password: str = Field(..., description="旧密码")
    new_password: str = Field(..., min_length=6, max_length=50, description="新密码")


# ============ 响应 Schema ============

class UserBase(BaseModel):
    """用户基本信息"""

    id: int
    username: str
    email: str
    avatar: Optional[str] = None
    phone: Optional[str] = None
    is_active: bool
    is_superuser: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UserResponse(UserBase):
    """用户详情响应"""

    last_login: Optional[datetime] = None


class UserListResponse(UserBase):
    """用户列表项响应"""
    pass


# ============ Token Schema ============

class Token(BaseModel):
    """Token 响应"""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenPayload(BaseModel):
    """Token 载荷"""

    sub: int  # user_id
    exp: datetime
    type: str  # access / refresh
