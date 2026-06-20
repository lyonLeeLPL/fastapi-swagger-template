# -*- coding: utf-8 -*-
"""
外部项目服务 - app/services/external_project_service.py

功能：
- 提供外部项目状态查询
- 封装对外部项目检查层的调用
"""

from __future__ import annotations

from typing import Optional

from app.core.config import Settings, get_settings
from app.external.external_project_checker import check_all_external_projects
from app.external.market_metrics_lite import check_market_metrics_lite_status
from app.db.pgsql_util_adapter import get_pgsql_util_adapter_status


def get_all_external_project_status(settings: Optional[Settings] = None) -> list[dict]:
    """获取所有外部项目状态"""
    return check_all_external_projects(settings)


def get_market_metrics_lite_status(settings: Optional[Settings] = None) -> dict:
    """获取 Market_Metrics_Lite 状态"""
    return check_market_metrics_lite_status(settings)


def get_pgsql_util_status() -> dict:
    """获取 PGSQL_Util 适配器状态"""
    return get_pgsql_util_adapter_status()
