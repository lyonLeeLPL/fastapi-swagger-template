# -*- coding: utf-8 -*-
"""数据库 Schema"""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field


class DBHealthResponse(BaseModel):
    """数据库健康检查结果"""
    database_enabled: bool
    use_external_pgsql_util: bool
    pgsql_util_imported: bool
    select_one_ok: bool
    error_message: Optional[str] = None


class ReadonlySQLRequest(BaseModel):
    """只读 SQL 请求"""
    sql: str = Field(..., description="只允许 SELECT 语句", min_length=1)
    params: Optional[dict[str, Any]] = Field(default=None, description="SQL 参数")


class ReadonlySQLResponse(BaseModel):
    """只读 SQL 执行结果"""
    sql: str
    columns: list[str] = []
    rows: list[Any] = []
    row_count: int = 0
    error_message: Optional[str] = None
