from datetime import datetime
from typing import Optional
from app.models import User
from app.schemas import UserCreate, UserUpdate
from app.core import get_password_hash, verify_password, create_tokens
from app.core.exceptions import NotFoundException, ConflictException, UnauthorizedException


class UserService:
    """用户服务层"""

    async def get_by_id(self, user_id: int) -> Optional[User]:
        """根据 ID 获取用户"""
        return await User.active().filter(id=user_id).first()

    async def get_by_email(self, email: str) -> Optional[User]:
        """根据邮箱获取用户"""
        return await User.active().filter(email=email).first()

    async def get_by_username(self, username: str) -> Optional[User]:
        """根据用户名获取用户"""
        return await User.active().filter(username=username).first()

    async def get_list(
        self,
        page: int = 1,
        page_size: int = 10,
        keyword: Optional[str] = None,
    ) -> tuple[list[User], int]:
        """获取用户列表（分页）"""
        query = User.active()

        if keyword:
            query = query.filter(
                username__icontains=keyword
            ) | query.filter(
                email__icontains=keyword
            )

        total = await query.count()
        users = await query.offset((page - 1) * page_size).limit(page_size).all()

        return users, total

    async def create(self, data: UserCreate) -> User:
        """创建用户"""
        # 检查邮箱是否已存在
        if await self.get_by_email(data.email):
            raise ConflictException("邮箱已被注册")

        # 检查用户名是否已存在
        if await self.get_by_username(data.username):
            raise ConflictException("用户名已被使用")

        # 创建用户
        user = await User.create(
            username=data.username,
            email=data.email,
            hashed_password=get_password_hash(data.password),
        )
        return user

    async def update(self, user_id: int, data: UserUpdate) -> User:
        """更新用户"""
        user = await self.get_by_id(user_id)
        if not user:
            raise NotFoundException("用户不存在")

        update_data = data.model_dump(exclude_unset=True)

        # 检查邮箱唯一性
        if "email" in update_data:
            existing = await self.get_by_email(update_data["email"])
            if existing and existing.id != user_id:
                raise ConflictException("邮箱已被使用")

        # 检查用户名唯一性
        if "username" in update_data:
            existing = await self.get_by_username(update_data["username"])
            if existing and existing.id != user_id:
                raise ConflictException("用户名已被使用")

        await user.update_from_dict(update_data).save()
        return user

    async def delete(self, user_id: int) -> None:
        """删除用户（软删除）"""
        user = await self.get_by_id(user_id)
        if not user:
            raise NotFoundException("用户不存在")
        await user.soft_delete()


class AuthService:
    """认证服务层"""

    def __init__(self):
        self.user_service = UserService()

    async def login(self, email: str, password: str) -> dict:
        """用户登录"""
        user = await self.user_service.get_by_email(email)

        if not user or not verify_password(password, user.hashed_password):
            raise UnauthorizedException("邮箱或密码错误")

        if not user.is_active:
            raise UnauthorizedException("账户已被禁用")

        # 更新最后登录时间
        user.last_login = datetime.now()
        await user.save()

        # 生成 Token
        tokens = create_tokens(user.id)

        return {
            "user": user,
            "tokens": tokens,
        }

    async def register(self, data: UserCreate) -> dict:
        """用户注册"""
        user = await self.user_service.create(data)
        tokens = create_tokens(user.id)

        return {
            "user": user,
            "tokens": tokens,
        }


# 服务单例
user_service = UserService()
auth_service = AuthService()
