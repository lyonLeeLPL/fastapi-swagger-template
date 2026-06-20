# -*- coding: utf-8 -*-
"""系统信息 Schema"""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel


class SystemInfoResponse(BaseModel):
    """系统信息"""
    python_version: str
    fastapi_version: str
    polars_version: str
    env: str
    project_root: str
    config_file: str


class SanitizedConfigResponse(BaseModel):
    """脱敏后的配置"""
    app: dict
    server: dict
    log: dict
    database: dict
    external_projects: dict
    polars: dict
