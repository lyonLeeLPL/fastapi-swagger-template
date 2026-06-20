# -*- coding: utf-8 -*-
"""
Polars 示例服务 - app/services/polars_demo_service.py

功能：
- 使用 Polars 创建示例 DataFrame
- 返回基础统计结果
- 确保结果可 JSON 序列化
"""

from __future__ import annotations

import polars as pl
from loguru import logger


def create_demo_dataframe() -> dict:
    """
    创建示例 DataFrame 并返回统计信息。

    :return: 包含行数、列数、字段名、统计结果和数据的字典
    """
    logger.info("正在创建 Polars 示例 DataFrame")

    df = pl.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "name": ["Alice", "Bob", "Charlie", "David", "Eve"],
        "age": [25, 30, 35, 40, 45],
        "score": [88.5, 92.0, 76.3, 95.1, 81.7],
    })

    logger.info(f"DataFrame 创建完成: {df.shape[0]} 行, {df.shape[1]} 列")

    # 基础统计
    stats_df = df.describe()
    stats_records = stats_df.to_dicts()

    # 数据本身
    data_records = df.to_dicts()

    return {
        "row_count": df.shape[0],
        "column_count": df.shape[1],
        "columns": df.columns,
        "dtypes": [str(dt) for dt in df.dtypes],
        "statistics": stats_records,
        "data": data_records,
    }
