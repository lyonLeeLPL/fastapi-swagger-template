# -*- coding: utf-8 -*-
"""
健康检查接口 - GET /api/v1/health

返回：
- 服务状态
- 版本
- 环境
- 当前时间
- 外部项目是否启用
- 数据库是否启用
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.config import get_settings
from app.core.response import success_response
from app.utils.time_utils import now_cst_str

router = APIRouter()


@router.get("/health", summary="健康检查", tags=["健康检查"])
async def health_check():
    """服务健康检查接口"""
    settings = get_settings()
    mml_cfg = settings.external_projects.market_metrics_lite

    data = {
        "status": "healthy",
        "version": settings.app.version,
        "env": settings.app.env,
        "current_time": now_cst_str(),
        "external_project_enabled": mml_cfg.enabled,
        "database_enabled": settings.database.enabled,
    }
    return success_response(data=data, message="服务运行正常")
