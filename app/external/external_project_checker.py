# -*- coding: utf-8 -*-
"""
外部项目检查器 - app/external/external_project_checker.py

功能：
- 检查所有配置的外部项目
- 输出结构化检查结果
- 启动时调用一次
- 提供 API 调用能力
"""

from __future__ import annotations

from typing import Optional

from loguru import logger

from app.core.config import Settings, get_settings
from app.external.market_metrics_lite import (
    check_market_metrics_lite_status,
    load as load_mml,
)


def check_all_external_projects(settings: Optional[Settings] = None) -> list[dict]:
    """
    检查所有外部项目，返回结构化结果列表。

    :param settings: 应用配置
    :return: 各外部项目检查结果列表
    """
    if settings is None:
        settings = get_settings()

    results = []

    # ── 检查 Market_Metrics_Lite ──
    logger.info("开始检查外部项目: Market_Metrics_Lite")
    mml_result = check_market_metrics_lite_status(settings)
    results.append(mml_result)

    # 汇总日志
    for r in results:
        name = r.get("project_name", "Unknown")
        enabled = r.get("enabled", False)
        ok = r.get("import_success", False)
        err = r.get("error_message")
        if not enabled:
            logger.info(f"外部项目 [{name}]: 已禁用")
        elif ok:
            logger.info(f"外部项目 [{name}]: 加载成功")
        else:
            logger.error(f"外部项目 [{name}]: 加载失败 - {err}")

    return results


def startup_check(settings: Optional[Settings] = None) -> bool:
    """
    启动时外部项目校验。

    - 执行加载与检查
    - 若 fail_fast=true 且导入失败，返回 False（调用方应终止启动）
    - 返回 True 表示通过

    :param settings: 应用配置
    :return: 是否通过启动校验
    """
    if settings is None:
        settings = get_settings()

    # 执行加载（内部会打日志）
    mml_result = load_mml(settings)

    mml_cfg = settings.external_projects.market_metrics_lite
    if mml_cfg.enabled and mml_cfg.fail_fast:
        if not mml_result.get("import_success", False):
            err = mml_result.get("error_message", "未知错误")
            logger.critical(f"外部项目 Market_Metrics_Lite 启用且 fail_fast=true，但导入失败: {err}")
            logger.critical("启动终止。请检查配置或禁用外部项目后重试。")
            return False

    return True
