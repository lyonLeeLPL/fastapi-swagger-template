# -*- coding: utf-8 -*-
"""
系统信息接口 - /api/v1/system

接口：
- GET /info    - 系统信息
- GET /config  - 脱敏配置
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.response import success_response
from app.services.system_service import get_system_info, get_sanitized_config

router = APIRouter(prefix="/system", tags=["系统信息"])


@router.get("/info", summary="系统信息")
async def system_info():
    """获取系统版本与环境信息"""
    data = get_system_info()
    return success_response(data=data, message="系统信息获取成功")


@router.get("/config", summary="脱敏配置")
async def sanitized_config():
    """获取脱敏后的应用配置（密码等敏感字段显示为 ******）"""
    data = get_sanitized_config()
    return success_response(data=data, message="配置获取成功")
