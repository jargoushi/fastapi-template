from tortoise import fields
from app.models.base import SoftDeleteModel


class User(SoftDeleteModel):
    """用户模型"""

    username = fields.CharField(max_length=50, unique=True, description="用户名")
    email = fields.CharField(max_length=100, unique=True, description="邮箱")
    hashed_password = fields.CharField(max_length=255, description="密码哈希")
    avatar = fields.CharField(max_length=255, null=True, description="头像URL")
    phone = fields.CharField(max_length=20, null=True, description="手机号")

    # 状态字段
    is_active = fields.BooleanField(default=True, description="是否激活")
    is_superuser = fields.BooleanField(default=False, description="是否管理员")

    # 登录信息
    last_login = fields.DatetimeField(null=True, description="最后登录时间")

    class Meta:
        table = "users"
        table_description = "用户表"

    class PydanticMeta:
        exclude = ["hashed_password"]

    def __str__(self) -> str:
        return f"User({self.id}: {self.username})"
