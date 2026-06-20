# -*- coding: utf-8 -*-
"""
数据库配置模块 - app/db/database.py

功能：
- 维护数据库配置信息
- 提供获取数据库连接参数的工具函数
"""

from __future__ import annotations

from typing import Optional

from loguru import logger

from app.core.config import Settings, get_settings


def get_db_connection_params(settings: Optional[Settings] = None) -> dict:
    """
    获取数据库连接参数（从 settings.yaml 读取）。

    注意：密码等敏感信息会包含在返回中，调用方需注意脱敏。

    :param settings: 应用配置
    :return: 连接参数字典
    """
    if settings is None:
        settings = get_settings()

    db = settings.database
    return {
        "host": db.host,
        "port": db.port,
        "username": db.username,
        "password": db.password,
        "database": db.database,
    }


def is_database_enabled(settings: Optional[Settings] = None) -> bool:
    """数据库是否启用"""
    if settings is None:
        settings = get_settings()
    return settings.database.enabled


def use_external_pgsql_util(settings: Optional[Settings] = None) -> bool:
    """是否使用外部 PGSQL_Util"""
    if settings is None:
        settings = get_settings()
    return settings.database.use_external_pgsql_util
