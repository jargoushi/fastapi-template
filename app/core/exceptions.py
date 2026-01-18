from fastapi import HTTPException, status


class AppException(HTTPException):
    """应用基础异常"""

    def __init__(
        self,
        status_code: int,
        message: str,
        detail: str = None,
    ):
        super().__init__(status_code=status_code, detail=message)
        self.message = message
        self.detail_info = detail


class NotFoundException(AppException):
    """资源不存在异常"""

    def __init__(self, message: str = "资源不存在"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, message=message)


class BadRequestException(AppException):
    """请求错误异常"""

    def __init__(self, message: str = "请求参数错误"):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, message=message)


class UnauthorizedException(AppException):
    """未授权异常"""

    def __init__(self, message: str = "未授权访问"):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, message=message)


class ForbiddenException(AppException):
    """权限不足异常"""

    def __init__(self, message: str = "权限不足"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, message=message)


class ConflictException(AppException):
    """冲突异常（如重复数据）"""

    def __init__(self, message: str = "数据冲突"):
        super().__init__(status_code=status.HTTP_409_CONFLICT, message=message)


# ============ 异常处理器注册 ============

def register_exception_handlers(app):
    """注册全局异常处理器"""
    from fastapi import Request
    from fastapi.responses import JSONResponse

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "code": exc.status_code,
                "message": exc.message,
                "detail": exc.detail_info,
            },
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "code": 500,
                "message": "服务器内部错误",
                "detail": str(exc) if app.debug else None,
            },
        )
