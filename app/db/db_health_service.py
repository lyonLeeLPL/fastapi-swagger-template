# -*- coding: utf-8 -*-
"""
数据库健康检查服务 - app/db/db_health_service.py

功能：
- 检查数据库配置是否启用
- 检查是否启用外部 PGSQL_Util.py
- 检查 PGSQL_Util.py 是否导入成功
- 尝试执行 SELECT 1 AS ok
- 所有异常记录日志，不允许静默失败
"""

from __future__ import annotations

from typing import Optional

from loguru import logger

from app.core.config import Settings, get_settings
from app.db.database import is_database_enabled, use_external_pgsql_util
from app.db.pgsql_util_adapter import test_database_connection, get_pgsql_util_status


def check_db_health(settings: Optional[Settings] = None) -> dict:
    """
    执行数据库健康检查。

    :param settings: 应用配置
    :return: 健康检查结果
    """
    if settings is None:
        settings = get_settings()

    db_enabled = is_database_enabled(settings)
    use_pgsql_util = use_external_pgsql_util(settings)

    result = {
        "database_enabled": db_enabled,
        "use_external_pgsql_util": use_pgsql_util,
        "pgsql_util_imported": False,
        "select_one_ok": False,
        "error_message": None,
    }

    if not db_enabled:
        logger.info("数据库未启用，跳过健康检查")
        result["error_message"] = "数据库未启用"
        return result

    if not use_pgsql_util:
        logger.info("未配置使用外部 PGSQL_Util，跳过连接测试")
        result["error_message"] = "未配置使用外部 PGSQL_Util"
        return result

    # 检查模块导入状态
    pgsql_status = get_pgsql_util_status()
    result["pgsql_util_imported"] = pgsql_status.get("module_imported", False)

    if not result["pgsql_util_imported"]:
        err = pgsql_status.get("error_message", "PGSQL_Util 模块未导入")
        logger.error(f"PGSQL_Util 未导入: {err}")
        result["error_message"] = f"PGSQL_Util 未导入: {err}"
        return result

    # 执行 SELECT 1
    logger.info("执行数据库连接健康检查: SELECT 1 AS ok")
    try:
        conn_result = test_database_connection()
        result["select_one_ok"] = conn_result.get("success", False)
        if not result["select_one_ok"]:
            result["error_message"] = conn_result.get("message", "连接测试失败")
            logger.error(f"数据库连接测试失败: {result['error_message']}")
        else:
            logger.info("数据库连接健康检查通过")
    except Exception as exc:
        logger.exception(f"数据库健康检查异常: {exc}")
        result["error_message"] = f"健康检查异常: {exc}"
        result["select_one_ok"] = False

    return result
