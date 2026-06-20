# -*- coding: utf-8 -*-
"""
异常定义与全局处理器 - app/core/exceptions.py

功能：
- 自定义业务异常类
- FastAPI 全局异常处理器注册
"""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import ORJSONResponse
from loguru import logger

from app.core.response import error_response


# ──────────────────────────────────────────────
#  自定义异常类
# ──────────────────────────────────────────────
class AppException(Exception):
    """通用业务异常"""

    def __init__(self, message: str = "业务异常", code: int = 400, data=None):
        self.message = message
        self.code = code
        self.data = data
        super().__init__(self.message)


class ExternalProjectError(AppException):
    """外部项目加载异常"""

    def __init__(self, message: str = "外部项目加载失败", code: int = 500):
        super().__init__(message=message, code=code)


class DatabaseError(AppException):
    """数据库操作异常"""

    def __init__(self, message: str = "数据库操作失败", code: int = 500):
        super().__init__(message=message, code=code)


class ConfigError(AppException):
    """配置错误异常"""

    def __init__(self, message: str = "配置错误", code: int = 500):
        super().__init__(message=message, code=code)


# ──────────────────────────────────────────────
#  全局异常处理器注册
# ──────────────────────────────────────────────
def register_exception_handlers(app: FastAPI) -> None:
    """注册全局异常处理器"""

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        logger.warning(f"业务异常: [{exc.code}] {exc.message}")
        return ORJSONResponse(
            status_code=200,
            content=error_response(message=exc.message, code=exc.code, data=exc.data),
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.exception(f"未捕获异常: {exc}")
        return ORJSONResponse(
            status_code=500,
            content=error_response(message="服务器内部错误", code=500),
        )
