# -*- coding: utf-8 -*-
"""
数据库接口 - /api/v1/db

接口：
- GET  /health           - 数据库健康检查
- POST /query-readonly   - 只读 SQL 测试
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.response import success_response, error_response
from app.db.db_health_service import check_db_health
from app.db.pgsql_util_adapter import execute_readonly_sql
from app.schemas.db import ReadonlySQLRequest

router = APIRouter(prefix="/db", tags=["数据库"])


@router.get("/health", summary="数据库健康检查")
async def db_health():
    """检查数据库连接状态（执行 SELECT 1 AS ok）"""
    data = check_db_health()
    return success_response(data=data, message="数据库健康检查完成")


@router.post("/query-readonly", summary="只读 SQL 测试")
async def query_readonly(req: ReadonlySQLRequest):
    """
    执行只读 SQL（仅允许 SELECT）。

    禁止 DROP、DELETE、UPDATE、INSERT、ALTER、TRUNCATE 等危险操作。
    """
    result = execute_readonly_sql(sql=req.sql, params=req.params)
    if result.get("success"):
        return success_response(data=result, message=result.get("message", "SQL 执行成功"))
    return error_response(
        message=result.get("message", "SQL 执行失败"),
        code=400,
        data=result,
    )
