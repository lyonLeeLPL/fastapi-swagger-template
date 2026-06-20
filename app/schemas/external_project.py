# -*- coding: utf-8 -*-
"""外部项目 Schema"""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel


class ExternalProjectStatus(BaseModel):
    """外部项目检查结果"""
    project_name: str
    enabled: bool
    project_root: str
    project_root_exists: bool
    mml_src_path: str
    mml_src_exists: bool
    pgsql_util_file: str
    pgsql_util_exists: bool
    import_module: str
    import_success: bool
    available_attrs: list[str] = []
    error_message: Optional[str] = None


class PgsqlUtilStatus(BaseModel):
    """PGSQL_Util 适配器状态"""
    module_imported: bool
    module_path: Optional[str] = None
    available_functions: list[str] = []
    common_methods_found: list[str] = []
    adapter_status: str = "未初始化"
    error_message: Optional[str] = None
