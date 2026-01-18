from fastapi import APIRouter, Depends, Query

from app.schemas import (
    UserUpdate,
    UserResponse,
    UserListResponse,
    ResponseBase,
    PaginatedResponse,
)
from app.services import user_service
from app.api.deps import get_current_user, get_current_active_superuser
from app.models import User

router = APIRouter(prefix="/users", tags=["用户"])


@router.get("", response_model=ResponseBase[PaginatedResponse[UserListResponse]])
async def get_users(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页数量"),
    keyword: str = Query(None, description="搜索关键词"),
    current_user: User = Depends(get_current_active_superuser),
):
    """
    获取用户列表（管理员）

    - **page**: 页码（默认1）
    - **page_size**: 每页数量（默认10，最大100）
    - **keyword**: 搜索关键词（可选）
    """
    users, total = await user_service.get_list(page, page_size, keyword)

    return ResponseBase(
        data=PaginatedResponse.create(
            data=[UserListResponse.model_validate(u) for u in users],
            total=total,
            page=page,
            page_size=page_size,
        )
    )


@router.get("/{user_id}", response_model=ResponseBase[UserResponse])
async def get_user(
    user_id: int,
    current_user: User = Depends(get_current_user),
):
    """获取用户详情"""
    user = await user_service.get_by_id(user_id)
    return ResponseBase(data=UserResponse.model_validate(user))


@router.put("/{user_id}", response_model=ResponseBase[UserResponse])
async def update_user(
    user_id: int,
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
):
    """
    更新用户信息

    - 普通用户只能更新自己的信息
    - 管理员可以更新任何用户
    """
    # 权限检查
    if not current_user.is_superuser and current_user.id != user_id:
        from app.core.exceptions import ForbiddenException
        raise ForbiddenException("只能修改自己的信息")

    user = await user_service.update(user_id, data)
    return ResponseBase(data=UserResponse.model_validate(user))


@router.delete("/{user_id}", response_model=ResponseBase)
async def delete_user(
    user_id: int,
    current_user: User = Depends(get_current_active_superuser),
):
    """删除用户（管理员）"""
    await user_service.delete(user_id)
    return ResponseBase(message="删除成功")
