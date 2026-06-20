# -*- coding: utf-8 -*-
"""
统一响应结构 - app/core/response.py

功能：
- 所有 API 统一返回结构
- 成功/失败响应辅助函数
- 支持 trace_id
"""

from __future__ import annotations

import uuid
from typing import Any, Optional

from fastapi.responses import ORJSONResponse


def _make_trace_id() -> str:
    return uuid.uuid4().hex[:16]


def success_response(
    data: Any = None,
    message: str = "OK",
    code: int = 0,
    trace_id: Optional[str] = None,
) -> dict:
    """统一成功响应"""
    return {
        "success": True,
        "code": code,
        "message": message,
        "data": data,
        "trace_id": trace_id or _make_trace_id(),
    }


def error_response(
    message: str = "Internal Server Error",
    code: int = 500,
    data: Any = None,
    trace_id: Optional[str] = None,
) -> dict:
    """统一失败响应"""
    return {
        "success": False,
        "code": code,
        "message": message,
        "data": data,
        "trace_id": trace_id or _make_trace_id(),
    }


def success_json(
    data: Any = None,
    message: str = "OK",
    code: int = 0,
    trace_id: Optional[str] = None,
    status_code: int = 200,
) -> ORJSONResponse:
    """返回 ORJSONResponse 格式的成功响应"""
    return ORJSONResponse(
        status_code=status_code,
        content=success_response(data=data, message=message, code=code, trace_id=trace_id),
    )


def error_json(
    message: str = "Internal Server Error",
    code: int = 500,
    data: Any = None,
    trace_id: Optional[str] = None,
    status_code: int = 200,
) -> ORJSONResponse:
    """返回 ORJSONResponse 格式的失败响应"""
    return ORJSONResponse(
        status_code=status_code,
        content=error_response(message=message, code=code, data=data, trace_id=trace_id),
    )
