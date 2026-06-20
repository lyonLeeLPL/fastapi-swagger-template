# -*- coding: utf-8 -*-
"""
Polars 数据示例接口 - GET /api/v1/data/demo

返回：
- 行数、列数、字段名
- 基础统计结果
- JSON 可序列化数据
"""

from __future__ import annotations

from fastapi import APIRouter

from app.core.response import success_response, error_response
from app.services.polars_demo_service import create_demo_dataframe

router = APIRouter(prefix="/data", tags=["数据示例"])


@router.get("/demo", summary="Polars 示例数据")
async def data_demo():
    """使用 Polars 创建示例 DataFrame 并返回统计信息"""
    try:
        data = create_demo_dataframe()
        return success_response(data=data, message="Polars 示例数据生成成功")
    except Exception as exc:
        return error_response(message=f"Polars 示例数据生成失败: {exc}", code=500)
