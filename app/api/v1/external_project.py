# -*- coding: utf-8 -*-
"""
外部项目状态接口 - /api/v1/external

接口：
- GET /market-metrics-lite/status         - MML 项目状态
- GET /market-metrics-lite/pgsql-util/status - PGSQL_Util 适配器状态
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.response import success_response
from app.services.external_project_service import (
    get_market_metrics_lite_status,
    get_pgsql_util_status,
)

router = APIRouter(prefix="/external", tags=["外部项目"])


@router.get(
    "/market-metrics-lite/status",
    summary="Market_Metrics_Lite 状态",
)
async def market_metrics_lite_status():
    """检查 Market_Metrics_Lite 外部项目加载状态"""
    data = get_market_metrics_lite_status()
    return success_response(data=data, message="外部项目状态查询完成")


@router.get(
    "/market-metrics-lite/pgsql-util/status",
    summary="PGSQL_Util 适配器状态",
)
async def pgsql_util_status():
    """检查 PGSQL_Util 模块导入状态与可用方法"""
    data = get_pgsql_util_status()
    return success_response(data=data, message="PGSQL_Util 适配器状态查询完成")
