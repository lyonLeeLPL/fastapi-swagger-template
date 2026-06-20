# -*- coding: utf-8 -*-
"""
彩色日志模块 - app/core/logger.py

功能：
- 使用 Loguru 实现彩色控制台日志
- 文件日志输出到 logs/ 目录
- 日志目录不存在时自动创建
- 日志目录不可写时启动失败
- 支持中文日志输出
"""

from __future__ import annotations

import sys
from pathlib import Path

from loguru import logger

from app.core.config import PROJECT_ROOT, Settings


# 移除 loguru 默认的 handler
logger.remove()

_initialized: bool = False


def setup_logger(settings: Settings) -> None:
    """
    初始化日志系统。

    :param settings: 应用配置
    :raises SystemExit: 日志目录不可写时终止启动
    """
    global _initialized
    if _initialized:
        return

    log_cfg = settings.log
    log_dir = Path(log_cfg.log_dir)
    if not log_dir.is_absolute():
        log_dir = PROJECT_ROOT / log_dir

    # 创建日志目录
    try:
        log_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"[FATAL] 无法创建日志目录: {log_dir}\n{exc}", file=sys.stderr)
        sys.exit(1)

    # 检查可写性
    test_file = log_dir / ".write_test"
    try:
        test_file.write_text("test", encoding="utf-8")
        test_file.unlink()
    except OSError as exc:
        print(f"[FATAL] 日志目录不可写: {log_dir}\n{exc}", file=sys.stderr)
        sys.exit(1)

    # 控制台 Handler（带颜色）
    logger.add(
        sys.stderr,
        level=log_cfg.level.upper(),
        colorize=log_cfg.console_color,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{module}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<level>{message}</level>"
        ),
    )

    # 文件 Handler
    if log_cfg.file_enabled:
        log_file = log_dir / "app_{time:YYYY-MM-DD}.log"
        logger.add(
            str(log_file),
            level=log_cfg.level.upper(),
            rotation=log_cfg.file_rotation,
            retention=log_cfg.file_retention,
            encoding="utf-8",
            format=(
                "{time:YYYY-MM-DD HH:mm:ss.SSS} | "
                "{level: <8} | "
                "{module}:{function}:{line} | "
                "{message}"
            ),
        )

    _initialized = True


def get_logger():
    """返回全局 loguru logger 实例"""
    return logger


def print_startup_banner_log(settings: Settings) -> None:
    """使用 loguru 打印启动横幅"""
    mml = settings.external_projects.market_metrics_lite
    logger.info("=" * 60)
    logger.info(f"  应用名称   : {settings.app.name}")
    logger.info(f"  应用版本   : {settings.app.version}")
    logger.info(f"  运行环境   : {settings.app.env}")
    logger.info(f"  调试模式   : {settings.app.debug}")
    logger.info(f"  监听地址   : {settings.server.host}:{settings.server.port}")
    logger.info(f"  日志目录   : {settings.log.log_dir}")
    logger.info(f"  日志级别   : {settings.log.level}")
    logger.info(f"  数据库启用 : {settings.database.enabled}")
    logger.info(f"  外部项目   : {mml.enabled}")
    if mml.enabled:
        logger.info(f"  MML 根目录 : {mml.project_root}")
        logger.info(f"  PGSQL_Util : {mml.pgsql_util_file}")
    logger.info("=" * 60)
