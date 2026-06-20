# -*- coding: utf-8 -*-
"""
系统服务 - app/services/system_service.py

功能：
- 获取系统信息
- 返回脱敏配置
"""

from __future__ import annotations

import sys
from typing import Optional

import fastapi
import polars

from app.core.config import PROJECT_ROOT, CONFIG_FILE, Settings, get_settings


_SENSITIVE_KEYS = {"password", "secret", "token", "api_key", "apikey", "passwd", "pwd"}


def _sanitize_dict(d: dict) -> dict:
    """递归脱敏字典中的敏感字段"""
    result = {}
    for k, v in d.items():
        if any(s in k.lower() for s in _SENSITIVE_KEYS):
            result[k] = "******"
        elif isinstance(v, dict):
            result[k] = _sanitize_dict(v)
        else:
            result[k] = v
    return result


def get_system_info() -> dict:
    """获取系统信息"""
    return {
        "python_version": sys.version,
        "fastapi_version": fastapi.__version__,
        "polars_version": polars.__version__,
        "env": get_settings().app.env,
        "project_root": str(PROJECT_ROOT),
        "config_file": str(CONFIG_FILE),
    }


def get_sanitized_config(settings: Optional[Settings] = None) -> dict:
    """获取脱敏后的配置"""
    if settings is None:
        settings = get_settings()
    raw = settings.model_dump()
    return _sanitize_dict(raw)
