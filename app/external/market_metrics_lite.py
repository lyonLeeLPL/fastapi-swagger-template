# -*- coding: utf-8 -*-
"""
Market Metrics Lite 外部项目适配层 - app/external/market_metrics_lite.py

功能：
- 根据 settings.yaml 配置引入 Market_Metrics_Lite 项目
- 检查目录与 PGSQL_Util.py 是否存在
- 将 mml_src_path 添加到 sys.path
- 使用 importlib 动态导入 PGSQL_Util 模块
- 提供模块获取方法与健康检查方法

注意：
- 不复制外部项目源码
- 不修改外部项目源码
- 导入失败时立即输出 ERROR 日志
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import ModuleType
from typing import Optional

from loguru import logger

from app.core.config import Settings, get_settings

# ──────────────────────────────────────────────
#  模块级状态
# ──────────────────────────────────────────────
_pgsql_util_module: Optional[ModuleType] = None
_load_result: dict = {}


def _reset_state() -> None:
    """重置模块状态（测试用）"""
    global _pgsql_util_module, _load_result
    _pgsql_util_module = None
    _load_result = {}


def load(settings: Optional[Settings] = None) -> dict:
    """
    加载 Market_Metrics_Lite 外部项目。

    :param settings: 应用配置，默认使用全局 get_settings()
    :return: 加载结果字典
    """
    global _pgsql_util_module, _load_result

    if settings is None:
        settings = get_settings()

    cfg = settings.external_projects.market_metrics_lite

    result = {
        "project_name": "Market_Metrics_Lite",
        "enabled": cfg.enabled,
        "project_root": cfg.project_root,
        "project_root_exists": False,
        "mml_src_path": cfg.mml_src_path,
        "mml_src_exists": False,
        "pgsql_util_file": cfg.pgsql_util_file,
        "pgsql_util_exists": False,
        "import_module": cfg.import_module,
        "import_success": False,
        "available_attrs": [],
        "error_message": None,
    }

    # ── 未启用 ──
    if not cfg.enabled:
        logger.info("外部项目 Market_Metrics_Lite 已禁用，跳过加载")
        result["error_message"] = "已禁用"
        _load_result = result
        return result

    logger.info("正在加载外部项目 Market_Metrics_Lite")

    # ── 检查 project_root ──
    project_root = Path(cfg.project_root)
    if not project_root.exists() or not project_root.is_dir():
        err = f"外部项目根目录不存在: {project_root}"
        logger.error(err)
        result["error_message"] = err
        _load_result = result
        return result
    result["project_root_exists"] = True
    logger.info(f"外部项目路径存在: {project_root}")

    # ── 检查 mml_src_path ──
    mml_src = Path(cfg.mml_src_path)
    if not mml_src.exists() or not mml_src.is_dir():
        err = f"mml_src 目录不存在: {mml_src}"
        logger.error(err)
        result["error_message"] = err
        _load_result = result
        return result
    result["mml_src_exists"] = True
    logger.info(f"mml_src 目录存在: {mml_src}")

    # ── 检查 PGSQL_Util.py ──
    pgsql_util_file = Path(cfg.pgsql_util_file)
    if not pgsql_util_file.exists() or not pgsql_util_file.is_file():
        err = f"PGSQL_Util.py 不存在: {pgsql_util_file}"
        logger.error(err)
        result["error_message"] = err
        _load_result = result
        return result
    result["pgsql_util_exists"] = True
    logger.info(f"PGSQL_Util.py 文件存在: {pgsql_util_file}")

    # ── 添加 sys.path ──
    # PGSQL_Util.py 内部使用 `from mml_src.xxx` 导入，
    # 因此需要将 project_root（mml_src 的父目录）添加到 sys.path
    project_root_str = str(project_root)
    if project_root_str not in sys.path:
        sys.path.insert(0, project_root_str)
        logger.info(f"已添加 project_root 到 sys.path: {project_root_str}")
    else:
        logger.debug(f"project_root 已在 sys.path 中: {project_root_str}")

    # 同时添加 mml_src 以支持 `from database.utils.PGSQL_Util` 导入
    mml_src_str = str(mml_src)
    if mml_src_str not in sys.path:
        sys.path.insert(0, mml_src_str)
        logger.info(f"已添加 mml_src 到 sys.path: {mml_src_str}")
    else:
        logger.debug(f"mml_src 已在 sys.path 中: {mml_src_str}")

    # ── 动态导入 ──
    try:
        module = importlib.import_module(cfg.import_module)
        _pgsql_util_module = module
        result["import_success"] = True
        result["available_attrs"] = [attr for attr in dir(module) if not attr.startswith("_")]
        logger.info(f"PGSQL_Util.py 导入成功，可用属性: {result['available_attrs']}")
    except Exception as exc:
        err = f"PGSQL_Util.py 导入失败: {exc}"
        logger.error(err)
        result["error_message"] = err
        result["import_success"] = False
        _load_result = result
        return result

    _load_result = result
    return result


def get_pgsql_util_module() -> Optional[ModuleType]:
    """获取已导入的 PGSQL_Util 模块，未导入时返回 None"""
    return _pgsql_util_module


def get_load_result() -> dict:
    """获取最近一次加载结果"""
    return _load_result


def check_market_metrics_lite_status(settings: Optional[Settings] = None) -> dict:
    """
    检查 Market_Metrics_Lite 状态（不重新加载，仅检查当前状态）。
    若尚未加载，则调用 load()。
    """
    if not _load_result:
        return load(settings)
    return _load_result
