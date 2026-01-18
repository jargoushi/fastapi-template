from tortoise import fields
from tortoise.models import Model
from datetime import datetime


class BaseModel(Model):
    """
    基础模型
    包含 id、创建时间、更新时间
    """

    id = fields.IntField(pk=True)
    created_at = fields.DatetimeField(auto_now_add=True, description="创建时间")
    updated_at = fields.DatetimeField(auto_now=True, description="更新时间")

    class Meta:
        abstract = True


class SoftDeleteModel(BaseModel):
    """
    软删除模型
    包含软删除标记和删除时间
    """

    is_deleted = fields.BooleanField(default=False, description="是否已删除")
    deleted_at = fields.DatetimeField(null=True, description="删除时间")

    class Meta:
        abstract = True

    async def soft_delete(self) -> None:
        """软删除"""
        self.is_deleted = True
        self.deleted_at = datetime.now()
        await self.save()

    async def restore(self) -> None:
        """恢复删除"""
        self.is_deleted = False
        self.deleted_at = None
        await self.save()

    @classmethod
    def active(cls):
        """返回未删除的记录查询集"""
        return cls.filter(is_deleted=False)
